import glob
import imagehash
from PIL import Image

my_img_url = './ariana.jpg'
my_hash = imagehash.average_hash(Image.open(my_img_url))

boys = glob.glob('./boys/*.jpg')
selected = boys[0]
accepted_diff = 1000
for boy in boys:
    boy_hash = imagehash.average_hash(Image.open(boy))
    diff = boy_hash - my_hash
    if diff < accepted_diff:
        selected = boy
        accepted_diff = diff

gf_img = Image.open(my_img_url)
bf_img = Image.open(selected)
couple_img = Image.new('RGB', (bf_img.width + gf_img.width, bf_img.height))
couple_img.paste(bf_img, (0, 0))
couple_img.paste(gf_img, (bf_img.width, 0))
couple_img.save('my_valentine_day_date.jpg')
couple_img.show()
