import pyshorteners

link = str(input("Input the link :"))
shortener = pyshorteners.Shortener()
x = shortener.tinyurl.short(link)
print(f"shortened link : {x}")