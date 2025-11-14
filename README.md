# CVE tracker for locally installed binaries


A very basic Vulnerability feed
```bash
python -m pip install --upgrade pip
pip install pandas feedparser streamlit
git clone https://github.com/bittcrak/vulnFeed
cd vulnFeed
streamlit run main.py
```