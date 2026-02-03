from app import app, GLOBAL_RESULTS
from unittest.mock import patch
import unittest

class TestReviewsFix(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    @patch('app.get_trustpilot_reviews')
    @patch('app.predict_sentiment_with_confidence')
    @patch('app.detect_multiple_aspects')
    def test_single_reviews_access(self, mock_aspects, mock_predict, mock_trustpilot):
        # Mock data
        mock_trustpilot.return_value = ["Single Review Text"]
        mock_predict.return_value = ("POSITIVE", 5, 0.9)
        mock_aspects.return_value = ["usability"]

        # 1. Perform Single Analysis
        self.app.post('/analyze', data={
            'url': 'https://www.trustpilot.com/review/single.com'
        })
        
        # 2. Access Reviews Page (defaulting to p1)
        response = self.app.get('/reviews')
        content = response.data.decode('utf-8')
        
        # 3. Verify reviews are present
        self.assertIn("Single Review Text", content)
        print("Single analysis reviews access passed!")

        # 4. Verify internal storage
        self.assertIn("p1", GLOBAL_RESULTS)
        self.assertEqual(len(GLOBAL_RESULTS["p1"]), 1)

if __name__ == '__main__':
    unittest.main()
