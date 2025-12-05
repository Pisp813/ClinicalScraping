# Clinical Scraping Project

A Python-based web scraper designed to extract podiatry clinic information from the MyFootDr website using the Wayback Machine archive. This project collects comprehensive clinic data including contact information, addresses, and services offered across various regions.

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Data Output](#data-output)
- [Technical Details](#technical-details)
- [Error Handling](#error-handling)
- [Rate Limiting](#rate-limiting)
- [Contributing](#contributing)
- [License](#license)
- [Disclaimer](#disclaimer)

## ✨ Features

- **Comprehensive Data Extraction**: Scrapes clinic name, address, email, phone, and services
- **Multi-Region Support**: Handles multiple geographic regions and their respective clinics
- **Archive-Based Scraping**: Uses Wayback Machine to access historical website data
- **Robust Error Handling**: Graceful handling of network issues and parsing errors
- **Rate Limiting**: Built-in delays to respect server resources
- **CSV Export**: Clean data export in CSV format for easy analysis
- **Progress Logging**: Real-time feedback on scraping progress

## 🔧 Prerequisites

- Python 3.7 or higher
- Internet connection (for accessing Wayback Machine)
- Basic understanding of web scraping concepts

## 📦 Installation

1. **Clone the repository** (if applicable) or ensure you have the project files:
   ```bash
   git clone <repository-url>
   cd ClinicalScraping
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Basic Usage

1. **Run the scraper**:
   ```bash
   python scrape.py
   ```

2. **Monitor the progress**: The script will display:
   - Number of regions found
   - Clinics being processed
   - Success/failure status for each clinic
   - Final summary with total clinics scraped

3. **Check the output**: Results will be saved to `myfootdr_clinics.csv`

### Advanced Usage

The scraper can be customized by modifying the configuration constants in `scrape.py`:

```python
# Configuration Constants
BASE_URL = "https://web.archive.org/web/20250708180027/https://www.myfootdr.com.au"
HEADERS = {
    'User-Agent': 'Your custom user agent here'
}
```

## 📁 Project Structure

```
ClinicalScraping/
├── scrape.py              # Main scraping script
├── requirements.txt       # Python dependencies
├── myfootdr_clinics.csv   # Output data file
└── README.md             # Project documentation
```

## ⚙️ Configuration

### Key Configuration Options

- **BASE_URL**: Wayback Machine URL for the archived MyFootDr website
- **HEADERS**: HTTP headers for browser-like requests
- **Rate Limiting**: Built-in 1-second delay between requests

### Customization

You can modify the following in `scrape.py`:

1. **User Agent**: Update the User-Agent string in HEADERS
2. **Rate Limiting**: Adjust the `time.sleep(1)` value
3. **Output Format**: Modify the CSV fieldnames or export format
4. **Data Selectors**: Update BeautifulSoup selectors if website structure changes

## 📊 Data Output

### CSV Structure

The scraper generates a CSV file with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Name of Clinic | Clinic name | "My FootDr Brisbane CBD" |
| Address | Full address | "Ground Level 324 Queen Street Brisbane QLD 4000" |
| Email | Contact email | "brisbanecbd@myfootdr.com.au" |
| Phone | Contact phone | "07 3634 5800" |
| Services | Available services | "Clinical Podiatry, Health Funds, Custom Foot Orthotics..." |

### Sample Output

```csv
Name of Clinic,Address,Email,Phone,Services
My FootDr Brisbane CBD,Ground Level 324 Queen Street Brisbane QLD 4000,brisbanecbd@myfootdr.com.au,07 3634 5800,"Clinical Podiatry, Health Funds, Custom Foot Orthotics, Video Gait Analysis, Fungal Nail Infection Laser Treatment, Diabetes and Footcare, Custom Footwear, National Disability Insurance Scheme (NDIS), CAM Walker (Moon Boot), Cosmetic Nail Restoration, Footwear, Cryotherapy For Plantar Warts, Resources"
```

## 🔍 Technical Details

### Libraries Used

- **BeautifulSoup4**: HTML parsing and data extraction
- **Requests**: HTTP requests to fetch web pages
- **CSV**: Data export functionality
- **Time**: Rate limiting and delays
- **urllib.parse**: URL manipulation
- **re**: Regular expressions for pattern matching

### Scraping Process

1. **Region Discovery**: Extracts region URLs from the main clinics page
2. **Clinic Collection**: Gathers individual clinic URLs from each region
3. **Data Extraction**: Scrapes detailed information from each clinic page
4. **Data Cleaning**: Processes and formats extracted information
5. **CSV Export**: Saves all data to a structured CSV file

### Data Extraction Methods

- **Clinic Names**: Extracted from `<h1>` tags
- **Addresses**: Parsed from address containers with icon removal
- **Emails**: Found in mailto links with icon filtering
- **Phone Numbers**: Extracted from call buttons
- **Services**: Collected from service section headers

## 🛡️ Error Handling

The scraper includes comprehensive error handling for:

- **Network Issues**: Connection timeouts, DNS failures
- **HTTP Errors**: 4xx and 5xx status codes
- **Parsing Errors**: Missing HTML elements, malformed data
- **Rate Limiting**: Automatic retry with exponential backoff
- **Data Validation**: Ensures data integrity before saving

## ⏱️ Rate Limiting

- **Built-in Delay**: 1-second delay between requests
- **Server Respect**: Designed to minimize server load
- **Configurable**: Delay can be adjusted in the script

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit your changes: `git commit -am 'Add some feature'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add comments for complex logic
- Test with different scenarios
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This scraper is designed for educational and research purposes. Please ensure you:

- Respect website terms of service
- Use the data responsibly
- Comply with data protection regulations
- Check the Wayback Machine's terms of use
- Consider the ethical implications of web scraping

### Legal Considerations

- Web scraping may be subject to legal restrictions
- Always check the website's robots.txt file
- Respect copyright and intellectual property rights
- Consider the impact on website servers

## 🐛 Troubleshooting

### Common Issues

1. **No data extracted**: Check internet connection and Wayback Machine availability
2. **Parsing errors**: Website structure may have changed - update selectors
3. **Rate limiting**: Increase delay between requests
4. **CSV encoding issues**: Ensure proper UTF-8 encoding

### Getting Help

If you encounter issues:

1. Check the console output for error messages
2. Verify your internet connection
3. Ensure all dependencies are installed
4. Check if the Wayback Machine URL is still valid

## 🔄 Updates and Maintenance

- Regularly check if the Wayback Machine URL is still accessible
- Update BeautifulSoup selectors if website structure changes
- Monitor for any changes in the target website's terms of service
- Keep dependencies updated for security and performance

---

**Note**: This scraper uses archived data from the Wayback Machine. The availability and structure of archived content may change over time, requiring periodic updates to the scraping logic.
