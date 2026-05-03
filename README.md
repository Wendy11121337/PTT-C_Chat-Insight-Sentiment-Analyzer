PTT 西洽版貼文分析與自動化統計系統 PTT C_Chat Insight & Sentiment Analyzer

專案簡介

本專案是一款專為 PTT C_Chat 看板開發的自動化輿情分析工具。透過 Python 爬蟲技術，使用者可自定義子主題與爬取範圍，系統不僅能擷取原始資料，更能針對貼文內容進行即時的情緒辨識與量化統計。本工具旨在將龐大且雜亂的社群討論轉化為直觀的數據報告，協助使用者快速掌握輿論風向。

開發動機

PTT 作為台灣重要的社群輿論場，其資訊量極大且更新迅速。若僅透過人工瀏覽，難以針對特定議題進行精確的規模化分析。
我開發此系統的目標，是為了實現「從擷取到分析」的一條龍自動化流程。透過設定參數（子主題、頁數），系統能自動過濾無關資訊，並將感性的文字轉化為理性的統計數據，解決資訊超載的問題，為社群趨勢觀察提供科學化的支持。

核心功能

參數化精準過濾：支援根據文章標題分類（如：[閒聊]、[情報]、[討論]）進行精確篩選，過濾掉不相關的內容，也可自訂關鍵字查詢相關貼文。

權重化情緒計算引擎：採用計分制演算法，透過預定義的正負向情緒字典對文本進行權重比對，將非結構化的社群言論轉化為可量化的情緒分數。

自動化輿情判定：系統根據計算分值自動判定貼文極性（正面、中立、負面），並統計特定主題下的情緒分佈佔比。

數據持久化與結構化輸出：將擷取的原始內容與分析後的統計結果存入資料庫，並提供結構化格式以便進行後續的行政報告撰寫或深度數據挖掘。

技術清單

Development & Analysis

Python: 專案核心語言，負責後端邏輯開發、數據清理與統計運算。

Requests / BeautifulSoup4: 處理網路協議（如：跳過 18 歲警示頁面）與 HTML 解析，實現高效數據擷取。

Rule-based NLP: 開發自定義情緒字典過濾機制，進行中文文本極性判斷。

Data & Web Interface

SQLite: 建立關係型資料庫，負責爬蟲資料的持久化儲存與結構化管理。

HTML5 / CSS3: 建構直觀的 Web 前端介面，用於呈現輿情分析結果與統計報表。


PTT C_Chat Insight & Sentiment Analyzer

Project Overview

This project is an automated sentiment analysis and data scraping tool designed for PTT C_Chat, Taiwan's largest ACG community. By leveraging Python-based web scraping, users can customize sub-topics and scraping ranges. Beyond raw data extraction, the system performs real-time sentiment identification and quantitative analysis, transforming fragmented forum discussions into intuitive data reports to help users grasp public opinion trends rapidly.

Motivation

As one of Taiwan’s most influential social media platforms, PTT generates a massive and rapid flow of information. Relying on manual browsing makes it nearly impossible to conduct precise, large-scale analysis on specific issues.
The goal of this project was to establish an end-to-end automated pipeline—from extraction to analysis. By allowing users to set parameters (sub-topics, page depth), the system automatically filters irrelevant noise and converts qualitative text into quantitative data, addressing information overload and providing scientific support for social trend observation.

Core Features

Parameterized Precision Filtering: Supports multi-layer filtering based on post category tags (e.g., [News], [Chat], [Discussion]) and custom keywords to ensure high data relevance and accuracy.

Weighted Sentiment Scoring Engine: Utilizes a scoring algorithm that performs text matching against pre-defined positive and negative sentiment dictionaries, converting unstructured social discourse into quantifiable sentiment scores.

Automated Sentiment Classification: The system automatically determines post polarity (Positive, Neutral, Negative) based on calculated scores and generates statistical distributions of sentiment for specific topics.

Data Persistence & Structured Output: Archives raw content and analysis results into a database, providing structured formats optimized for administrative reporting or further data mining.

Tech Stack

Development & Analysis

Python: The core language for backend logic development, data cleaning, and statistical computation.

Requests & BeautifulSoup4: Handles network protocols (e.g., bypassing age-verification gates) and HTML parsing for high-efficiency data extraction.

Rule-based NLP: A custom-developed sentiment dictionary mechanism used for Chinese text polarity identification.

Data & Web Interface

SQLite: A relational database used for the persistence and structured management of scraped data.

HTML5 / CSS3: For building a clean and intuitive web interface to visualize sentiment analysis results and statistical reports.
