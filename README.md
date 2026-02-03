# Product Review Analyzer & Comparator

A web application that analyzes customer sentiments from **Trustpilot** and **Apple App Store** reviews. It supports single-product key aspect analysis and side-by-side product comparison using a BERT-based sentiment model.

## Features

-   **Dual Mode Analysis**:
    -   **Single Analysis**: Deep dive into one product's reviews.
    -   **Compare Products**: Side-by-side comparison of two products to see which one is better.
-   **Platform Support**:
    -   Trustpilot (`trustpilot.com`)
    -   Apple App Store (`apps.apple.com`)
-   **Sentiment Analysis**: Uses a BERT model to classify sentiments (Positive/Negative) with confidence scores.
-   **Aspect Detection**: Automatically identifies key aspects like "Usability", "Performance", "Support", etc.
-   **Visualizations**: Interactive charts showing the distribution of sentiments across different aspects.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application**:
    ```bash
    python app.py
    ```

3.  **Access the UI**:
    Open your browser and navigate to `http://127.0.0.1:5000`.

## Usage

### Single Analysis
1.  Click the "**Single Analysis**" tab on the home page.
2.  Paste a valid Trustpilot or Apple App Store URL.
3.  Click "**Analyze Review**".
4.  View the overall score, aspect breakdown, and individual reviews.

### Product Comparison
1.  Click the "**Compare Products**" tab.
2.  Paste the first product URL in the "Product 1" field.
3.  Paste the second product URL in the "Product 2" field.
4.  Click "**Compare Products**".
5.  See the winner based on sentiment score and compare their aspect charts side-by-side.

## Project Structure
-   `app.py`: Main Flask application handling routes and logic.
-   `scraper/`: Modules for scraping Trustpilot and Apple App Store.
-   `sentiment/`: Sentiment analysis model and aspect extraction logic.
-   `templates/`: HTML templates for the UI (`index.html`, `result.html`, `comparison.html`, `reviews.html`).
-   `static/`: CSS styles and JavaScript files.
