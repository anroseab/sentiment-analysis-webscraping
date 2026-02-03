from app import app
from unittest.mock import patch
import unittest

class TestDualMode(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    @patch('app.get_trustpilot_reviews')
    @patch('app.predict_sentiment_with_confidence')
    @patch('app.detect_multiple_aspects')
    def test_single_analysis(self, mock_aspects, mock_predict, mock_trustpilot):
        mock_trustpilot.return_value = ["Good app"]
        mock_predict.return_value = ("POSITIVE", 5, 0.9)
        mock_aspects.return_value = ["usability"]

        response = self.app.post('/analyze', data={
            'url': 'https://www.trustpilot.com/review/single.com'
        })
        
        content = response.data.decode('utf-8')
        self.assertIn("Analysis Result", content) # Title of result.html
        self.assertIn("Overall Product Score", content)

    @patch('app.get_trustpilot_reviews')
    @patch('app.predict_sentiment_with_confidence')
    @patch('app.detect_multiple_aspects')
    def test_comparison_analysis(self, mock_aspects, mock_predict, mock_trustpilot):
        mock_trustpilot.return_value = ["Review"]
        mock_predict.return_value = ("POSITIVE", 5, 0.9)
        mock_aspects.return_value = ["quality"]

        response = self.app.post('/analyze', data={
            'url1': 'https://www.trustpilot.com/review/p1.com',
            'url2': 'https://www.trustpilot.com/review/p2.com'
        })

        content = response.data.decode('utf-8')
        self.assertIn("Comparison Analysis", content) # Title of comparison.html
        self.assertIn("Product 1", content)
        self.assertIn("Product 2", content)

if __name__ == '__main__':
    unittest.main()
