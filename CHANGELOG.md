# Changelog

## Version 1.0.0

### Added
- Customer ticket submission form using FastAPI.
- Synthetic dataset containing 600 customer support tickets.
- Multilingual language detection for English, Hindi, Bangla, Hinglish and Banglish.
- Automatic ticket classification using TF-IDF and Logistic Regression.
- Urgency and priority detection using rule-based logic.
- Automatic support team routing.
- Multilingual predefined suggested reply templates.
- Agent dashboard for ticket management.
- Agent reply editing and saving functionality.
- SQLite database integration using SQLAlchemy.
- Automated tests using Pytest.
- Basic input validation.
- Dockerfile and Docker Compose configuration.

### Improved
- Integrated ticket processing with FastAPI.
- Improved Bangla language detection by handling shared punctuation correctly.
- Added deployment preparation using Docker.
- Added model evaluation using a separate training and testing split.

### Testing and Evaluation
- Automated tests: 9 out of 9 passed.
- Language detection accuracy: 98.83% on 600 synthetic records.
- Ticket classification accuracy: 100% on a 120-record held-out test split.

### Limitations
- Romanised language detection is keyword-based.
- Suggested replies use predefined templates rather than an LLM.
- More diverse real-world data is required for reliable performance evaluation.
- Agent authentication is not yet implemented.