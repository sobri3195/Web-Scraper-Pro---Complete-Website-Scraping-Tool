import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import requests
from bs4 import BeautifulSoup
import json
import csv
import pandas as pd
from datetime import datetime
import threading
import time
import os
from urllib.parse import urljoin, urlparse
import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import logging

class WebScraperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Web Scraper Pro - Complete Website Scraping Tool")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Scraping variables
        self.scraping_data = []
        self.is_scraping = False
        self.driver = None
        
        # Create GUI components
        self.create_widgets()
        self.setup_styles()
        
    def setup_styles(self):
        """Configure modern styling for the GUI"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'), foreground='#34495e')
        style.configure('Success.TLabel', foreground='#27ae60')
        style.configure('Error.TLabel', foreground='#e74c3c')
        
        # Configure buttons
        style.configure('Action.TButton', font=('Arial', 10, 'bold'), padding=10)
        style.configure('Success.TButton', background='#27ae60', foreground='white')
        
    def create_widgets(self):
        """Create and organize all GUI widgets"""
        # Main title
        title_frame = tk.Frame(self.root, bg='#f0f0f0')
        title_frame.pack(fill='x', padx=20, pady=10)
        
        title_label = ttk.Label(title_frame, text="🌐 Web Scraper Pro", style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame, text="Complete Website Scraping & Data Extraction Tool", 
                                 style='Header.TLabel')
        subtitle_label.pack()
        
        # Author information
        author_frame = tk.Frame(self.root, bg='#f0f0f0')
        author_frame.pack(fill='x', padx=20, pady=5)
        
        author_label = ttk.Label(author_frame, text="👨‍💻 Author: Letda Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE", 
                               style='Header.TLabel', foreground='#2c3e50')
        author_label.pack()
        
        contact_frame = tk.Frame(self.root, bg='#f0f0f0')
        contact_frame.pack(fill='x', padx=20, pady=2)
        
        github_label = ttk.Label(contact_frame, text="GitHub: github.com/sobri3195", 
                               style='Header.TLabel', foreground='#3498db')
        github_label.pack(side='left', padx=10)
        
        email_label = ttk.Label(contact_frame, text="Email: muhammadsobrimaulana31@gmail.com", 
                              style='Header.TLabel', foreground='#e74c3c')
        email_label.pack(side='left', padx=10)
        
        # Donation section
        donation_frame = tk.Frame(self.root, bg='#f0f0f0')
        donation_frame.pack(fill='x', padx=20, pady=5)
        
        donation_label = ttk.Label(donation_frame, text="💝 Support Development: ", 
                                 style='Header.TLabel', foreground='#27ae60')
        donation_label.pack(side='left')
        
        donation_link = ttk.Label(donation_frame, text="https://lynk.id/muhsobrimaulana", 
                                style='Header.TLabel', foreground='#e67e22', cursor='hand2')
        donation_link.pack(side='left', padx=5)
        
        # Add clickable functionality to donation link
        donation_link.bind("<Button-1>", lambda e: self.open_donation_link())
        donation_link.bind("<Enter>", lambda e: donation_link.configure(foreground='#d35400'))
        donation_link.bind("<Leave>", lambda e: donation_link.configure(foreground='#e67e22'))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Main scraping tab
        self.create_scraping_tab()
        
        # Settings tab
        self.create_settings_tab()
        
        # Results tab
        self.create_results_tab()
        
        # Status bar
        self.create_status_bar()
        
    def create_scraping_tab(self):
        """Create the main scraping interface tab"""
        scraping_frame = ttk.Frame(self.notebook)
        self.notebook.add(scraping_frame, text="🔍 Web Scraping")
        
        # URL input section
        url_frame = ttk.LabelFrame(scraping_frame, text="Target Website", padding=20)
        url_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(url_frame, text="Website URL:").grid(row=0, column=0, sticky='w', pady=5)
        self.url_entry = ttk.Entry(url_frame, width=80, font=('Arial', 10))
        self.url_entry.grid(row=0, column=1, padx=10, pady=5, sticky='ew')
        self.url_entry.insert(0, "https://meducine.storage.googleapis.com/documents/membership")
        
        # Scraping options
        options_frame = ttk.LabelFrame(scraping_frame, text="Scraping Options", padding=20)
        options_frame.pack(fill='x', padx=20, pady=10)
        
        # Method selection
        ttk.Label(options_frame, text="Scraping Method:").grid(row=0, column=0, sticky='w', pady=5)
        self.method_var = tk.StringVar(value="requests")
        method_combo = ttk.Combobox(options_frame, textvariable=self.method_var, 
                                  values=["requests", "selenium"], state="readonly", width=20)
        method_combo.grid(row=0, column=1, padx=10, pady=5, sticky='w')
        
        # Data extraction options
        ttk.Label(options_frame, text="Extract:").grid(row=1, column=0, sticky='w', pady=5)
        
        self.extract_text = tk.BooleanVar(value=True)
        self.extract_links = tk.BooleanVar(value=True)
        self.extract_images = tk.BooleanVar(value=True)
        self.extract_tables = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Text Content", variable=self.extract_text).grid(row=1, column=1, sticky='w', padx=10)
        ttk.Checkbutton(options_frame, text="Links", variable=self.extract_links).grid(row=1, column=2, sticky='w', padx=10)
        ttk.Checkbutton(options_frame, text="Images", variable=self.extract_images).grid(row=1, column=3, sticky='w', padx=10)
        ttk.Checkbutton(options_frame, text="Tables", variable=self.extract_tables).grid(row=1, column=4, sticky='w', padx=10)
        
        # Advanced options
        ttk.Label(options_frame, text="Max Pages:").grid(row=2, column=0, sticky='w', pady=5)
        self.max_pages_var = tk.StringVar(value="10")
        ttk.Entry(options_frame, textvariable=self.max_pages_var, width=10).grid(row=2, column=1, padx=10, pady=5, sticky='w')
        
        ttk.Label(options_frame, text="Delay (seconds):").grid(row=2, column=2, sticky='w', pady=5)
        self.delay_var = tk.StringVar(value="1")
        ttk.Entry(options_frame, textvariable=self.delay_var, width=10).grid(row=2, column=3, padx=10, pady=5, sticky='w')
        
        # Control buttons
        button_frame = tk.Frame(scraping_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        self.start_button = ttk.Button(button_frame, text="🚀 Start Scraping", 
                                     command=self.start_scraping, style='Action.TButton')
        self.start_button.pack(side='left', padx=5)
        
        self.stop_button = ttk.Button(button_frame, text="⏹️ Stop Scraping", 
                                    command=self.stop_scraping, style='Action.TButton', state='disabled')
        self.stop_button.pack(side='left', padx=5)
        
        self.clear_button = ttk.Button(button_frame, text="🗑️ Clear Results", 
                                     command=self.clear_results, style='Action.TButton')
        self.clear_button.pack(side='left', padx=5)
        
        # Progress section
        progress_frame = ttk.LabelFrame(scraping_frame, text="Scraping Progress", padding=20)
        progress_frame.pack(fill='x', padx=20, pady=10)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill='x', pady=5)
        
        self.status_label = ttk.Label(progress_frame, text="Ready to start scraping...", style='Header.TLabel')
        self.status_label.pack(pady=5)
        
        # Log output
        log_frame = ttk.LabelFrame(scraping_frame, text="Scraping Log", padding=20)
        log_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, font=('Consolas', 9))
        self.log_text.pack(fill='both', expand=True)
        
    def create_settings_tab(self):
        """Create the settings configuration tab"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="⚙️ Settings")
        
        # Browser settings
        browser_frame = ttk.LabelFrame(settings_frame, text="Browser Configuration", padding=20)
        browser_frame.pack(fill='x', padx=20, pady=10)
        
        self.headless_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(browser_frame, text="Headless Mode (No GUI)", variable=self.headless_var).pack(anchor='w', pady=5)
        
        self.user_agent_var = tk.StringVar(value="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        ttk.Label(browser_frame, text="User Agent:").pack(anchor='w', pady=5)
        ttk.Entry(browser_frame, textvariable=self.user_agent_var, width=80).pack(fill='x', pady=5)
        
        # Request settings
        request_frame = ttk.LabelFrame(settings_frame, text="Request Configuration", padding=20)
        request_frame.pack(fill='x', padx=20, pady=10)
        
        self.timeout_var = tk.StringVar(value="30")
        ttk.Label(request_frame, text="Request Timeout (seconds):").pack(anchor='w', pady=5)
        ttk.Entry(request_frame, textvariable=self.timeout_var, width=20).pack(anchor='w', pady=5)
        
        self.retry_var = tk.StringVar(value="3")
        ttk.Label(request_frame, text="Retry Attempts:").pack(anchor='w', pady=5)
        ttk.Entry(request_frame, textvariable=self.retry_var, width=20).pack(anchor='w', pady=5)
        
        # Output settings
        output_frame = ttk.LabelFrame(settings_frame, text="Output Configuration", padding=20)
        output_frame.pack(fill='x', padx=20, pady=10)
        
        self.output_dir_var = tk.StringVar(value="./scraped_data")
        ttk.Label(output_frame, text="Output Directory:").pack(anchor='w', pady=5)
        
        output_dir_frame = tk.Frame(output_frame)
        output_dir_frame.pack(fill='x', pady=5)
        
        ttk.Entry(output_dir_frame, textvariable=self.output_dir_var, width=60).pack(side='left', fill='x', expand=True)
        ttk.Button(output_dir_frame, text="Browse", command=self.browse_output_dir).pack(side='right', padx=5)
        
        # Save settings button
        ttk.Button(settings_frame, text="💾 Save Settings", command=self.save_settings, 
                  style='Action.TButton').pack(pady=20)
        
    def create_results_tab(self):
        """Create the results display and export tab"""
        results_frame = ttk.Frame(self.notebook)
        self.notebook.add(results_frame, text="📊 Results")
        
        # Results summary
        summary_frame = ttk.LabelFrame(results_frame, text="Scraping Summary", padding=20)
        summary_frame.pack(fill='x', padx=20, pady=10)
        
        self.summary_text = tk.Text(summary_frame, height=8, font=('Arial', 10))
        self.summary_text.pack(fill='x', pady=5)
        
        # Export options
        export_frame = ttk.LabelFrame(results_frame, text="Export Data", padding=20)
        export_frame.pack(fill='x', padx=20, pady=10)
        
        export_button_frame = tk.Frame(export_frame)
        export_button_frame.pack(fill='x', pady=10)
        
        ttk.Button(export_button_frame, text="📄 Export to JSON", 
                  command=lambda: self.export_data('json')).pack(side='left', padx=5)
        ttk.Button(export_button_frame, text="📊 Export to CSV", 
                  command=lambda: self.export_data('csv')).pack(side='left', padx=5)
        ttk.Button(export_button_frame, text="📋 Export to Excel", 
                  command=lambda: self.export_data('excel')).pack(side='left', padx=5)
        ttk.Button(export_button_frame, text="📝 Export to TXT", 
                  command=lambda: self.export_data('txt')).pack(side='left', padx=5)
        
        # Results treeview
        tree_frame = ttk.LabelFrame(results_frame, text="Scraped Data", padding=20)
        tree_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Create treeview with scrollbars
        tree_container = tk.Frame(tree_frame)
        tree_container.pack(fill='both', expand=True)
        
        self.tree = ttk.Treeview(tree_container, columns=('Type', 'Content', 'URL'), show='tree headings')
        self.tree.heading('#0', text='Item')
        self.tree.heading('Type', text='Type')
        self.tree.heading('Content', text='Content')
        self.tree.heading('URL', text='URL')
        
        # Configure column widths
        self.tree.column('#0', width=200)
        self.tree.column('Type', width=100)
        self.tree.column('Content', width=400)
        self.tree.column('URL', width=300)
        
        # Add scrollbars
        tree_scroll_y = ttk.Scrollbar(tree_container, orient='vertical', command=self.tree.yview)
        tree_scroll_x = ttk.Scrollbar(tree_container, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)
        
        # Grid layout for tree and scrollbars
        self.tree.grid(row=0, column=0, sticky='nsew')
        tree_scroll_y.grid(row=0, column=1, sticky='ns')
        tree_scroll_x.grid(row=1, column=0, sticky='ew')
        
        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)
        
    def create_status_bar(self):
        """Create the status bar at the bottom"""
        self.status_bar = ttk.Label(self.root, text="Ready", relief='sunken', anchor='w')
        self.status_bar.pack(side='bottom', fill='x')
        
    def open_donation_link(self):
        """Open donation link in default browser"""
        import webbrowser
        try:
            webbrowser.open("https://lynk.id/muhsobrimaulana")
            self.log_message("Donation link opened in browser")
        except Exception as e:
            self.log_message(f"Failed to open donation link: {str(e)}")
            
    def browse_output_dir(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory()
        if directory:
            self.output_dir_var.set(directory)
            
    def log_message(self, message):
        """Add message to log with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def update_status(self, message):
        """Update status bar and label"""
        self.status_label.config(text=message)
        self.status_bar.config(text=message)
        self.root.update_idletasks()
        
    def start_scraping(self):
        """Start the web scraping process in a separate thread"""
        if self.is_scraping:
            return
            
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a valid URL")
            return
            
        # Validate URL
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, url)
        
        # Clear previous results
        self.clear_results()
        
        # Start scraping in separate thread
        self.is_scraping = True
        self.start_button.config(state='disabled')
        self.stop_button.config(state='normal')
        
        scraping_thread = threading.Thread(target=self.scrape_website, args=(url,))
        scraping_thread.daemon = True
        scraping_thread.start()
        
    def stop_scraping(self):
        """Stop the scraping process"""
        self.is_scraping = False
        if self.driver:
            try:
                self.driver.quit()
                self.driver = None
            except:
                pass
        
        self.start_button.config(state='normal')
        self.stop_button.config(state='disabled')
        self.update_status("Scraping stopped by user")
        self.log_message("Scraping stopped by user")
        
    def scrape_website(self, url):
        """Main scraping function"""
        try:
            self.log_message(f"Starting to scrape: {url}")
            self.update_status("Initializing scraping...")
            
            method = self.method_var.get()
            if method == "selenium":
                self.scrape_with_selenium(url)
            else:
                self.scrape_with_requests(url)
                
        except Exception as e:
            self.log_message(f"Error during scraping: {str(e)}")
            self.update_status(f"Error: {str(e)}")
        finally:
            self.is_scraping = False
            self.start_button.config(state='normal')
            self.stop_button.config(state='disabled')
            self.update_status("Scraping completed")
            
    def scrape_with_requests(self, url):
        """Scrape using requests and BeautifulSoup"""
        try:
            self.log_message("Using requests method for scraping")
            
            headers = {
                'User-Agent': self.user_agent_var.get(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Connection': 'keep-alive',
            }
            
            timeout = int(self.timeout_var.get())
            retry_count = int(self.retry_var.get())
            
            for attempt in range(retry_count):
                try:
                    response = requests.get(url, headers=headers, timeout=timeout)
                    response.raise_for_status()
                    break
                except requests.RequestException as e:
                    if attempt == retry_count - 1:
                        raise e
                    self.log_message(f"Attempt {attempt + 1} failed, retrying...")
                    time.sleep(2)
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract data based on user preferences
            self.extract_data_from_soup(soup, url)
            
        except Exception as e:
            self.log_message(f"Error with requests method: {str(e)}")
            raise e
            
    def scrape_with_selenium(self, url):
        """Scrape using Selenium WebDriver"""
        try:
            self.log_message("Using Selenium method for scraping")
            self.update_status("Initializing browser...")
            
            # Setup Chrome options
            chrome_options = Options()
            if self.headless_var.get():
                chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument(f"--user-agent={self.user_agent_var.get()}")
            
            # Initialize WebDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            self.log_message("Browser initialized successfully")
            self.update_status("Loading webpage...")
            
            # Navigate to URL
            self.driver.get(url)
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            self.log_message("Page loaded successfully")
            self.update_status("Extracting data...")
            
            # Get page source and parse with BeautifulSoup
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            # Extract data
            self.extract_data_from_soup(soup, url)
            
        except Exception as e:
            self.log_message(f"Error with Selenium method: {str(e)}")
            raise e
        finally:
            if self.driver:
                try:
                    self.driver.quit()
                    self.driver = None
                except:
                    pass
                    
    def extract_data_from_soup(self, soup, base_url):
        """Extract data from BeautifulSoup object"""
        self.log_message("Extracting data from webpage...")
        
        # Extract text content
        if self.extract_text.get():
            self.extract_text_content(soup, base_url)
            
        # Extract links
        if self.extract_links.get():
            self.extract_links_content(soup, base_url)
            
        # Extract images
        if self.extract_images.get():
            self.extract_images_content(soup, base_url)
            
        # Extract tables
        if self.extract_tables.get():
            self.extract_tables_content(soup, base_url)
            
        # Update progress
        self.progress_var.set(100)
        self.update_status("Data extraction completed")
        self.log_message(f"Successfully extracted {len(self.scraping_data)} items")
        
        # Update results display
        self.update_results_display()
        
    def extract_text_content(self, soup, base_url):
        """Extract text content from the webpage"""
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Get text content
        text = soup.get_text()
        
        # Clean up text
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        if text:
            self.scraping_data.append({
                'type': 'text',
                'content': text[:500] + '...' if len(text) > 500 else text,
                'url': base_url,
                'full_content': text
            })
            
    def extract_links_content(self, soup, base_url):
        """Extract links from the webpage"""
        links = soup.find_all('a', href=True)
        
        for link in links:
            href = link.get('href')
            text = link.get_text(strip=True)
            
            if href and text:
                # Make relative URLs absolute
                absolute_url = urljoin(base_url, href)
                
                self.scraping_data.append({
                    'type': 'link',
                    'content': text,
                    'url': absolute_url,
                    'full_content': href
                })
                
    def extract_images_content(self, soup, base_url):
        """Extract images from the webpage"""
        images = soup.find_all('img')
        
        for img in images:
            src = img.get('src')
            alt = img.get('alt', 'No alt text')
            
            if src:
                # Make relative URLs absolute
                absolute_url = urljoin(base_url, src)
                
                self.scraping_data.append({
                    'type': 'image',
                    'content': alt,
                    'url': absolute_url,
                    'full_content': src
                })
                
    def extract_tables_content(self, soup, base_url):
        """Extract tables from the webpage"""
        tables = soup.find_all('table')
        
        for i, table in enumerate(tables):
            table_data = []
            
            # Extract table headers
            headers = []
            header_row = table.find('thead')
            if header_row:
                header_cells = header_row.find_all(['th', 'td'])
                headers = [cell.get_text(strip=True) for cell in header_cells]
            
            # Extract table rows
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                row_data = [cell.get_text(strip=True) for cell in cells]
                if row_data:
                    table_data.append(row_data)
            
            if table_data:
                # Convert to string representation
                table_str = " | ".join([" | ".join(row) for row in table_data])
                
                self.scraping_data.append({
                    'type': 'table',
                    'content': f"Table {i+1}: {table_str[:200]}...",
                    'url': base_url,
                    'full_content': table_data
                })
                
    def update_results_display(self):
        """Update the results treeview with scraped data"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Add scraped data to treeview
        for i, item in enumerate(self.scraping_data):
            item_id = f"item_{i}"
            self.tree.insert('', 'end', item_id, text=f"Item {i+1}", 
                           values=(item['type'], item['content'], item['url']))
            
        # Update summary
        self.update_summary()
        
    def update_summary(self):
        """Update the summary text with scraping statistics"""
        summary = f"Scraping Summary\n"
        summary += f"{'='*50}\n\n"
        summary += f"Total Items Extracted: {len(self.scraping_data)}\n\n"
        
        # Count by type
        type_counts = {}
        for item in self.scraping_data:
            item_type = item['type']
            type_counts[item_type] = type_counts.get(item_type, 0) + 1
            
        for item_type, count in type_counts.items():
            summary += f"{item_type.title()}: {count}\n"
            
        summary += f"\nScraping completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(1.0, summary)
        
    def clear_results(self):
        """Clear all scraped results"""
        self.scraping_data = []
        self.progress_var.set(0)
        
        # Clear treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Clear summary
        self.summary_text.delete(1.0, tk.END)
        
        # Clear log
        self.log_text.delete(1.0, tk.END)
        
        self.update_status("Results cleared")
        
    def export_data(self, format_type):
        """Export scraped data to various formats"""
        if not self.scraping_data:
            messagebox.showwarning("Warning", "No data to export")
            return
            
        try:
            # Create output directory if it doesn't exist
            output_dir = self.output_dir_var.get()
            os.makedirs(output_dir, exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"scraped_data_{timestamp}"
            
            if format_type == 'json':
                filepath = os.path.join(output_dir, f"{filename}.json")
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(self.scraping_data, f, indent=2, ensure_ascii=False)
                    
            elif format_type == 'csv':
                filepath = os.path.join(output_dir, f"{filename}.csv")
                with open(filepath, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=['type', 'content', 'url'])
                    writer.writeheader()
                    for item in self.scraping_data:
                        writer.writerow({
                            'type': item['type'],
                            'content': item['content'],
                            'url': item['url']
                        })
                        
            elif format_type == 'excel':
                filepath = os.path.join(output_dir, f"{filename}.xlsx")
                df = pd.DataFrame(self.scraping_data)
                df.to_excel(filepath, index=False, engine='openpyxl')
                
            elif format_type == 'txt':
                filepath = os.path.join(output_dir, f"{filename}.txt")
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write("Web Scraping Results\n")
                    f.write("=" * 50 + "\n\n")
                    
                    for i, item in enumerate(self.scraping_data, 1):
                        f.write(f"Item {i}:\n")
                        f.write(f"Type: {item['type']}\n")
                        f.write(f"Content: {item['content']}\n")
                        f.write(f"URL: {item['url']}\n")
                        f.write("-" * 30 + "\n\n")
                        
            messagebox.showinfo("Success", f"Data exported successfully to:\n{filepath}")
            self.log_message(f"Data exported to {filepath}")
            
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export data: {str(e)}")
            self.log_message(f"Export error: {str(e)}")
            
    def save_settings(self):
        """Save current settings"""
        try:
            settings = {
                'headless_mode': self.headless_var.get(),
                'user_agent': self.user_agent_var.get(),
                'timeout': self.timeout_var.get(),
                'retry_attempts': self.retry_var.get(),
                'output_directory': self.output_dir_var.get()
            }
            
            with open('scraper_settings.json', 'w') as f:
                json.dump(settings, f, indent=2)
                
            messagebox.showinfo("Success", "Settings saved successfully")
            self.log_message("Settings saved to scraper_settings.json")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")
            
    def load_settings(self):
        """Load saved settings"""
        try:
            if os.path.exists('scraper_settings.json'):
                with open('scraper_settings.json', 'r') as f:
                    settings = json.load(f)
                    
                self.headless_var.set(settings.get('headless_mode', True))
                self.user_agent_var.set(settings.get('user_agent', self.user_agent_var.get()))
                self.timeout_var.set(settings.get('timeout', '30'))
                self.retry_var.set(settings.get('retry_attempts', '3'))
                self.output_dir_var.set(settings.get('output_directory', './scraped_data'))
                
                self.log_message("Settings loaded from scraper_settings.json")
                
        except Exception as e:
            self.log_message(f"Failed to load settings: {str(e)}")
            
    def on_closing(self):
        """Handle application closing"""
        if self.is_scraping:
            if messagebox.askokcancel("Quit", "Scraping is in progress. Do you want to quit?"):
                self.stop_scraping()
                self.root.destroy()
        else:
            self.root.destroy()

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = WebScraperGUI(root)
    
    # Load saved settings
    app.load_settings()
    
    # Set up closing handler
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Start the GUI
    root.mainloop()

if __name__ == "__main__":
    main()
        