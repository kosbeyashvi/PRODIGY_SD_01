
# Temperature Converter Web Application

A web-based temperature converter built using Python and Flask. It allows users to convert temperatures between Celsius, Fahrenheit, and Kelvin through a simple and responsive interface.

## Features

- Convert between Celsius, Fahrenheit, and Kelvin.
- Simple web interface with a unit selection dropdown.
- Input validation and error handling.
- Prevents temperatures below absolute zero.
- Displays all three temperature units.
- Automated testing using Pytest.
- Continuous Integration using GitHub Actions.

## Technologies Used

- Python 3.12
- Flask
- HTML5
- CSS3
- Pytest
- Git and GitHub
- GitHub Actions

## Project Structure

```text
PRODIGY_SD_01/
├── .github/
│   └── workflows/
│       └── tests.yml
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   └── test_converter.py
├── app.py
├── converter.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/kosbeyashvi/PRODIGY_SD_01.git
   ```

2. Navigate to the project directory:

   ```bash
   cd PRODIGY_SD_01
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

4. Activate the virtual environment:

   ```bash
   source venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

Start the Flask development server:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Run Automated Tests

Execute:

```bash
pytest -v
```

The project includes five automated tests covering temperature conversions and input validation.

## Continuous Integration

GitHub Actions automatically runs the automated tests whenever code is pushed to the main branch or a pull request is opened against it.

## Internship Task

Developed as Task 1 of the Software Development Internship Program at Prodigy InfoTech.

## Author

Yashvi Kosbe

## Application Screenshot

![Temperature Converter Screenshot](screenshots/screenshot.png)
