from pathlib import Path

files = Path(__file__).parent
source = (files / "b174_review_sources.py").read_text("utf-8")
source = source.replace('"b174-review-sources"', '"b174-quiz-comparison-sources"')
source = source.replace('forms = ["必ずしも", "別に", "大して"]', 'forms = ["健康", "警備", "枚", "一枚"]')
exec(compile(source, str(files / "b174-review-comparisons-effective.py"), "exec"))
