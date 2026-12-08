"""UI workflow checks using Streamlit's in-process app runner."""
from pathlib import Path
import unittest

try:
    from streamlit.testing.v1 import AppTest
except ImportError:
    AppTest = None

@unittest.skipIf(AppTest is None, 'Install requirements.txt to run UI workflow checks.')
class AppTests(unittest.TestCase):
    def app(self):
        result = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=30).run()
        self.assertEqual(len(result.exception),0)
        return result

    def test_base_launch_and_defer(self):
        app=self.app()
        self.assertEqual(app.metric[0].value,'DEFER_TARGET')
        self.assertEqual(app.metric[1].value,'DEFER')

    def test_margin_failure_and_reset(self):
        app=self.app()
        app.number_input(key='price').set_value(95.).run()
        self.assertEqual(app.metric[0].value,'CONSIDER_CONDITIONAL_SLEEVE')
        app.slider(key='margin').set_value(-1.).run()
        self.assertEqual(app.metric[0].value,'STOP')
        next(button for button in app.button if button.label=='Restore all base controls').click().run()
        self.assertEqual(app.number_input(key='price').value,153.29)
        self.assertEqual(app.slider(key='margin').value,0.)
        self.assertEqual(app.metric[0].value,'DEFER_TARGET')
        self.assertEqual(len(app.exception),0)

    def test_missing_manual_attribution_does_not_accept(self):
        app=self.app()
        next(button for button in app.button if button.label=='Validate and retain this actual manual response').click().run()
        self.assertTrue(any('actual failure' in item.value for item in app.error))
        self.assertEqual(len(app.exception),0)

    def test_standard_stresses_render(self):
        app=self.app()
        next(button for button in app.button if button.label=='Run standard developer stress suite').click().run()
        self.assertEqual(len(app.exception),0)
        self.assertGreaterEqual(len(app.dataframe),5)

if __name__=='__main__':
    unittest.main()
