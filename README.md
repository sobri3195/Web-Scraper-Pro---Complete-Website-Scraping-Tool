# 🌐 Web Scraper Pro - Complete Website Scraping Tool

A powerful and user-friendly Python GUI application for web scraping with comprehensive data extraction capabilities.

## ✨ Features

- **Modern GUI Interface**: Clean, intuitive design with tabbed interface
- **Multiple Scraping Methods**: Support for both requests (fast) and Selenium (JavaScript rendering)
- **Comprehensive Data Extraction**: Extract text, links, images, and tables
- **Export Options**: Multiple export formats (JSON, CSV, Excel, TXT)
- **Configurable Settings**: Customizable timeouts, retries, user agents
- **Real-time Progress**: Live progress tracking and detailed logging
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- Chrome browser (for Selenium method)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python web_scraper_gui.py
```

## 📖 Usage Guide

### 1. Getting Started
1. Launch the application
2. The target URL is pre-filled with the specified website
3. Choose your scraping method and extraction options
4. Click "🚀 Start Scraping" to begin

### 2. Scraping Methods

#### Requests Method (Recommended for static content)
- **Pros**: Fast, lightweight, no browser required
- **Cons**: Cannot handle JavaScript-rendered content
- **Best for**: Static websites, HTML content

#### Selenium Method (For dynamic content)
- **Pros**: Handles JavaScript, dynamic content, user interactions
- **Cons**: Slower, requires Chrome browser
- **Best for**: Single Page Applications (SPAs), dynamic websites

### 3. Data Extraction Options

- **Text Content**: Extract all text from the webpage
- **Links**: Extract all hyperlinks with their text
- **Images**: Extract image URLs and alt text
- **Tables**: Extract table data in structured format

### 4. Advanced Settings

- **Max Pages**: Limit the number of pages to scrape
- **Delay**: Add delay between requests (respectful scraping)
- **Timeout**: Request timeout in seconds
- **Retry Attempts**: Number of retry attempts for failed requests
- **User Agent**: Customize the browser user agent string

### 5. Exporting Data

The application supports multiple export formats:

- **JSON**: Structured data format, preserves all information
- **CSV**: Spreadsheet format, good for data analysis
- **Excel**: Advanced spreadsheet with multiple sheets
- **TXT**: Human-readable text format

## 🎯 Example: Scraping the Target Website

The application is pre-configured to scrape:
```
https://meducine.storage.googleapis.com/documents/membership
```

This website appears to be a Google Cloud Storage bucket containing membership documents. The scraper will:

1. Extract all text content from the page
2. Find all downloadable links and documents
3. Identify any images or media files
4. Extract table data if present
5. Provide comprehensive results for analysis

## ⚙️ Configuration

### Settings Tab
- **Browser Configuration**: Headless mode, custom user agents
- **Request Configuration**: Timeouts, retry attempts
- **Output Configuration**: Custom output directory

### Saving Settings
- Click "💾 Save Settings" to persist your configuration
- Settings are automatically loaded on startup

## 📊 Understanding Results

### Results Tab Features
- **Summary**: Overview of extracted data with counts by type
- **Data Tree**: Hierarchical view of all scraped items
- **Export Options**: Multiple format export capabilities

### Data Structure
Each scraped item contains:
- **Type**: text, link, image, or table
- **Content**: Preview of the extracted content
- **URL**: Source URL or absolute path
- **Full Content**: Complete extracted data

## 🔧 Troubleshooting

### Common Issues

1. **Chrome Driver Issues**
   - Ensure Chrome browser is installed
   - The application automatically downloads the correct driver version

2. **Permission Errors**
   - Check if the output directory is writable
   - Run as administrator if needed

3. **Network Timeouts**
   - Increase timeout values in settings
   - Check your internet connection
   - Some websites may block automated requests

4. **Memory Issues**
   - Limit the number of pages to scrape
   - Clear results between scraping sessions

### Performance Tips

- Use the requests method for static content
- Enable headless mode for Selenium (faster)
- Set appropriate delays to avoid overwhelming servers
- Clear results regularly to free memory

## 🛡️ Ethical Scraping

- **Respect robots.txt**: Check website's scraping policies
- **Rate Limiting**: Use appropriate delays between requests
- **Terms of Service**: Ensure compliance with website terms
- **Server Load**: Don't overwhelm servers with excessive requests

## 📁 File Structure

```
web_scraper/
├── web_scraper_gui.py      # Main application file
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── scraper_settings.json   # User settings (auto-generated)
└── scraped_data/          # Output directory (auto-generated)
```

## 🚀 Advanced Usage

### Custom Scraping Scripts
You can extend the application by creating custom extraction methods:

```python
def custom_extraction(self, soup, base_url):
    # Your custom extraction logic here
    custom_data = soup.find_all('div', class_='custom-class')
    # Process and add to self.scraping_data
```

### Batch Processing
- Use the application to scrape multiple URLs
- Export results in your preferred format
- Process data with external tools (Excel, Python scripts)

## 👨‍💻 Author

**Letda Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE**

- **GitHub**: [github.com/sobri3195](https://github.com/sobri3195)
- **Email**: [muhammadsobrimaulana31@gmail.com](mailto:muhammadsobrimaulana31@gmail.com)
- **Certifications**: 
  - CEH (Certified Ethical Hacker)
  - OSCP (Offensive Security Certified Professional)
  - OSCE (Offensive Security Certified Expert)

## 💝 Donasi

Jika aplikasi ini bermanfaat bagi Anda, pertimbangkan untuk memberikan donasi:

**💳 [Donasi via Lynk.id](https://lynk.id/muhsobrimaulana)**

Donasi Anda akan membantu pengembangan aplikasi dan proyek open source lainnya.

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the documentation
- Submitting pull requests

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Review the application logs
3. Ensure all dependencies are properly installed
4. Check your internet connection and firewall settings

**Need direct help?** Contact the author at [muhammadsobrimaulana31@gmail.com](mailto:muhammadsobrimaulana31@gmail.com)

---

**Happy Scraping! 🎉**

*Remember to always respect website terms of service and implement responsible scraping practices.*

---

**© 2024 Letda Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE**
