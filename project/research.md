
## Online Course Aggregator
Student and project:
Student: Vahora Sakira Anas Bhai
Enrollment id: 2024015067
Project type: Web scraping and web application

## Purpose and expected result:
The application collects course listings from a small set of supported sources and presents course titles, categories, durations, prices, and source links in one searchable place. Each item should show when it was checked because course availability and prices can change.

## Main features:
- Collect listings from configured public pages or feeds.
- Extract title, provider, category, duration, price text, and course URL.
- Normalize records and remove duplicates from repeated checks.
- Search and filter by category, duration, price, or provider.
- Show the source and last-checked time for each course.

## other features:
- Keep existing saved courses and show a clear error/status message if a source page fails to load or its HTML layout changes.
- Avoid guessing unclear prices or durations — keep them as listed or mark them as not specified.
- Provide a manual refresh option to update listings and record check timestamps for data freshness.
- Support keyword/topic search alongside filters and include a clear/reset option to view all courses again.
- Link each course to its original source page so users can verify final details and compare options easily.

## Research
An online course aggregator is a search-and-discovery platform that indexes educational content from multiple universities, MOOC platforms, and independent providers into a single searchable catalog. Rather than hosting courses directly, pure aggregators help learners compare pricing, reviews, duration, and certification options across the web.

1. What I Am Building
A web scraping and web application project that collects course listings from supported public pages or feeds and shows title, provider, category, duration, price text, and course URL in one searchable place. It removes duplicates during repeated checks, lets users search and filter by category, duration, price, or provider, and displays the source and last-checked time for each course.

2. Why I Am Doing This Research Before Coding
Plan the structure early: Decide what fields to extract, how to clean text, and how to prevent duplicate entries before writing the scraper and web pages.
Handle changing course details: Since prices and availability change over time, showing the source and last-checked time helps users trust the data.

3. Additional Benefits of This Project
Saves time for learners: Instead of opening multiple websites one by one, users can compare courses in one place.
Cleaner data for filtering: Normalizing messy text (like different price or duration formats) makes search and filters work smoothly.
Easy to expand later: Keeping source rules and cleaning steps organized makes it easy to add more sources or features later without rewriting everything.
Good portfolio & learning value: Combines real-world data collection, data cleaning, deduplication, and web UI skills in one complete project.

## References

1.From youtube:
(I)Web Scraping Tutorial using Python and BeautifulSoup in Hindi (CodeWithHarry)
https://youtu.be/uufDGjTuq34?si=6OeKApLpIDXVDGs2
(II)Web Scraping with Python - Beautiful Soup Crash Course (freeCodeCamp)
https://youtu.be/XVv6mJpFOb0?si=tDjvmFoTe1bpdkmi

2.From github:
(I)Course Web Scraping with BeautifulSoup & Flask
https://github.com/aravind-selvam/course_web_scrapping?hl=en-US
(II)Web Scraping using Flask & BeautifulSoup
https://github.com/RoshanSharma7/Web-Scraping?hl=en-US