import scrapy

class BooksSpider(scrapy.Spider):
    name = "books"
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        # 🔹 Ambil semua kategori dari sidebar
        categories = response.css(".side_categories ul li ul li a")
        for category in categories:
            category_name = category.css("::text").get().strip()
            category_link = response.urljoin(category.attrib["href"])
            
            # Panggil parse_category untuk tiap kategori
            yield scrapy.Request(
                url=category_link,
                callback=self.parse_category,
                meta={"category": category_name}
            )

    def parse_category(self, response):
        category_name = response.meta["category"]

        # 🔹 Ambil semua buku di halaman kategori
        for book in response.css("article.product_pod"):
            rating_class = book.css("p.star-rating::attr(class)").get()
            rating = rating_class.replace("star-rating", "").strip() if rating_class else "Unknown"

            yield {
                "title": book.css("h3 a::attr(title)").get(),
                "price": book.css("p.price_color::text").get(),
                "availability": book.css("p.instock.availability::text").re_first("\w+"),
                "category": category_name,
                "rating": rating,
            }

        # 🔁 Lanjut ke halaman berikutnya dalam kategori
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse_category,
                meta={"category": category_name}
            )