from icrawler.builtin import BingImageCrawler

def crawl(keyword, folder):
    crawler = BingImageCrawler(storage={'root_dir': folder})
    crawler.crawl(keyword=keyword, max_num=50)

# BOTOL (udah aman, skip kalau mau)
crawl("botol minum", "data/dataset_kustom/botol")

# GELAS (tambah variasi)
crawl("gelas kaca", "data/dataset_custom/gelas")
crawl("gelas minum air", "data/dataset_custom/gelas")
crawl("gelas transparan", "data/dataset_custom/gelas")

# PIRING (ini yang kurang)
crawl("piring makan", "data/dataset_custom/piring")
crawl("piring putih", "data/dataset_custom/piring")
crawl("piring keramik", "data/dataset_custom/piring")
crawl("piring plastik", "data/dataset_custom/piring")
