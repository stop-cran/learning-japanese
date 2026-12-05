package io.github.stopcran.kanji.ui

import android.app.Application
import android.content.Context
import android.content.res.Configuration
import android.os.Looper
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.MutableState
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithText
import androidx.room.Room
import io.github.stopcran.kanji.Services
import io.github.stopcran.kanji.core.content.ContentParser
import io.github.stopcran.kanji.core.content.WordArticle
import io.github.stopcran.kanji.core.words.WordDirection
import io.github.stopcran.kanji.core.words.WordStacks
import io.github.stopcran.kanji.data.AppDatabase
import io.github.stopcran.kanji.data.ReviewStateEntity
import io.github.stopcran.kanji.data.Settings
import io.github.stopcran.kanji.data.WordEntity
import io.github.stopcran.kanji.data.toEntity
import java.io.File
import java.security.MessageDigest
import java.util.Locale
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import org.robolectric.annotation.SQLiteMode

/**
 * TEMPORARY acceptance harness for learning-japanese#73 / kanji-cards-android#153 (not committed).
 * Feeds the exact committed bytes of the content candidate's words/搾る.md and words/絞る.md through the real
 * ContentParser.parseWord -> WordArticle.toEntity -> Room -> WordQuizScreen path. Inputs come from
 * KANJI_CARDS_ACCEPTANCE_73_DIR and are bound by SHA-256; a missing directory fails rather than skips.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [28], application = Application::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@SQLiteMode(SQLiteMode.Mode.NATIVE)
class ContentTypingHintAcceptanceTest {
    @get:Rule val rule = createComposeRule()

    private lateinit var db: AppDatabase
    private lateinit var services: Services
    private val source get() = services.settings.source.value.id
    private val stack = WordStacks.all.id

    private val expectedSha = mapOf(
        "搾る" to "8a5a9173962eebee49a61b4aea08ee4194492770e1563295e6f74df332d36c1d",
        "絞る" to "90912aae8dddab439201d1e6767b823382546b77bc2cc222286125feae975a23",
    )

    private val english: Context by lazy {
        val application = RuntimeEnvironment.getApplication()
        application.createConfigurationContext(Configuration(application.resources.configuration).apply { setLocale(Locale.ENGLISH) })
    }
    private val russian: Context by lazy {
        english.createConfigurationContext(Configuration(english.resources.configuration).apply {
            setLocale(Locale.forLanguageTag("ru"))
        })
    }

    @Before
    fun setUp() {
        val context = RuntimeEnvironment.getApplication()
        context.getSharedPreferences("settings", 0).edit().clear().commit()
        db = Room.inMemoryDatabaseBuilder(context, AppDatabase::class.java).allowMainThreadQueries().build()
        services = Services(db, Settings(context), context)
        services.settings.setWeekPlan("FFFFFFF")
        services.settings.setN4Unlocked(true)
        services.settings.setWordStack(stack)
    }

    @After
    fun tearDown() {
        db.close()
    }

    private fun bytes(word: String): ByteArray {
        val dir = System.getenv("KANJI_CARDS_ACCEPTANCE_73_DIR")
            ?: throw AssertionError("KANJI_CARDS_ACCEPTANCE_73_DIR is not set")
        val data = File(dir, "$word.md").readBytes()
        val sha = MessageDigest.getInstance("SHA-256").digest(data).joinToString("") { "%02x".format(it) }
        assertEquals("input hash for $word", expectedSha.getValue(word), sha)
        return data
    }

    private fun article(word: String, stripHint: Boolean = false): WordArticle {
        var text = String(bytes(word), Charsets.UTF_8)
        if (stripHint) {
            val lines = text.split("\n")
            assertEquals(1, lines.count { it.startsWith("typing_hint:") })
            text = lines.filterNot { it.startsWith("typing_hint:") }.joinToString("\n")
        }
        return ContentParser.parseWord("words/$word.md", text)
    }

    /** Filler words only complete a choice deck; they carry no typing hint. */
    private val fillers = listOf("猫" to "ねこ", "犬" to "いぬ", "山" to "やま", "川" to "かわ", "空" to "そら")

    private fun install(articles: List<WordArticle>, direction: WordDirection, dueWords: Set<String>) = runBlocking {
        db.content().insertWords(articles.map { it.toEntity(source) })
        db.content().insertWords(fillers.mapIndexed { i, (w, r) ->
            WordEntity(source, w, r, "Filler meaning $i", "noun", "", "", "Body", 5)
        })
        for (word in articles.map { it.word } + fillers.map { it.first }) {
            val due = if (word in dueWords) 999L else Long.MAX_VALUE / 2
            for (mode in setOf(WordDirection.JpToEn.mode, direction.gate.mode, direction.mode)) {
                val modeDue = if (mode == direction.mode) due else 999L
                db.reviews().putState(ReviewStateEntity(source, stack, word, mode.name, "Review", 3.0, 5.0, modeDue, 500, 2, 0))
            }
        }
    }

    private fun mount(direction: WordDirection): Pair<MutableState<Context>, WordQuizViewModel> {
        val context = mutableStateOf(english)
        val vm = WordQuizViewModel(services)
        rule.setContent {
            CompositionLocalProvider(
                LocalContext provides context.value,
                LocalConfiguration provides context.value.resources.configuration,
            ) {
                MaterialTheme { WordQuizScreen("wquiz:1:${direction.code}", {}, {}, {}, vm) }
            }
        }
        val end = System.currentTimeMillis() + 10_000
        while (System.currentTimeMillis() < end) {
            shadowOf(Looper.getMainLooper()).idle()
            rule.waitForIdle()
            val ready = when (direction) {
                WordDirection.Type -> vm.ui is WordQuizUi.TypeQuestion
                else -> vm.ui is WordQuizUi.Question
            }
            if (ready) return context to vm
            Thread.sleep(10)
        }
        throw AssertionError("No $direction question appeared: ${vm.ui}")
    }

    private fun assertNoCaption() {
        rule.onNodeWithText("Spelling hint", substring = true).assertDoesNotExist()
        rule.onNodeWithText("Подсказка к написанию", substring = true).assertDoesNotExist()
    }

    @Test
    fun parsedArticlesKeepIdentityAndCarryOnlyTheHint() {
        val sakubo = article("搾る")
        assertEquals("扌", sakubo.typingHint)
        assertEquals("しぼる", sakubo.reading)
        assertEquals("squeeze out juice; milk", sakubo.title)
        assertEquals("wago", sakubo.type)
        assertEquals(listOf("搾"), sakubo.kanji)
        assertEquals(listOf("wago", "godan-verb", "transitive", "pressure"), sakubo.tags)
        assertNull(sakubo.jlpt)
        assertEquals(listOf("絞る", "搾取", "取る"), sakubo.quizExclusions)

        val shiboru = article("絞る")
        assertEquals("糸", shiboru.typingHint)
        assertEquals("しぼる", shiboru.reading)
        assertEquals("wring; squeeze; narrow down", shiboru.title)
        assertEquals(listOf("絞"), shiboru.kanji)
        assertEquals(listOf("wago", "verb", "godan", "transitive"
            , "pressure"), shiboru.tags)
        assertEquals(2, shiboru.jlpt)
        assertEquals(listOf("締める", "減らす", "下げる", "叱る", "訓練", "ぎゅうぎゅう"), shiboru.quizExclusions)

        for (word in listOf("搾る", "絞る")) {
            val with = article(word)
            val without = article(word, stripHint = true)
            assertNull(without.typingHint)
            assertEquals("only typing_hint differs for $word", without, with.copy(typingHint = null))
            assertTrue("hint never becomes a tag for $word", with.typingHint !in with.tags)
            // Room round trip of the real entity keeps every field, including the hint.
            runBlocking { db.content().insertWords(listOf(with.toEntity(source))) }
            val stored = runBlocking { db.content().words(source) }.single { it.word == word }
            assertEquals(with.toEntity(source), stored)
        }
    }

    private fun assertTypedCaption(word: String, hint: String, stripHint: Boolean = false) {
        install(listOf(article(word, stripHint)), WordDirection.Type, setOf(word))
        val (context, vm) = mount(WordDirection.Type)
        assertEquals(word, (vm.ui as WordQuizUi.TypeQuestion).word.word)
        for (locale in listOf(english, russian, english)) {
            rule.runOnIdle { context.value = locale }
            if (stripHint) {
                assertNoCaption()
                rule.onNodeWithText(hint, substring = true).assertDoesNotExist()
            } else {
                val ru = locale === russian
                rule.onNodeWithText(if (ru) "Подсказка к написанию: $hint" else "Spelling hint: $hint").assertIsDisplayed()
                rule.onNodeWithText(if (ru) "Spelling hint: $hint" else "Подсказка к написанию: $hint").assertDoesNotExist()
            }
        }
    }

    @Test
    fun typeShowsRealSakuboHintInEnglishAndRussian() = assertTypedCaption("搾る", "扌")

    @Test
    fun typeShowsRealShiboruHintInEnglishAndRussian() = assertTypedCaption("絞る", "糸")

    @Test
    fun negativeControlSakuboWithoutHintLineShowsNoCaption() = assertTypedCaption("搾る", "扌", stripHint = true)

    @Test
    fun negativeControlShiboruWithoutHintLineShowsNoCaption() = assertTypedCaption("絞る", "糸", stripHint = true)

    private fun assertEnToJpHasNoCue(target: String) {
        install(listOf(article("搾る"), article("絞る")), WordDirection.EnToJp, setOf(target))
        val (context, vm) = mount(WordDirection.EnToJp)
        val question = vm.ui as WordQuizUi.Question
        assertEquals(target, question.word.word)
        for (locale in listOf(english, russian)) {
            rule.runOnIdle { context.value = locale }
            assertNoCaption()
            for (radical in listOf("扌", "糸")) {
                assertTrue(
                    "radical $radical shown in EnToJp ($target)",
                    rule.onAllNodesWithText(radical, substring = true, useUnmergedTree = true).fetchSemanticsNodes().isEmpty(),
                )
            }
            assertTrue(rule.onAllNodesWithText(target, substring = true, useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty())
        }
    }

    @Test
    fun enToJpForRealSakuboShowsNoCue() = assertEnToJpHasNoCue("搾る")

    @Test
    fun enToJpForRealShiboruShowsNoCue() = assertEnToJpHasNoCue("絞る")
}
