import imageio.v3 as iio

filenames = ['bjørn gif.png', 'bjørn gif 2.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('bjørn.gif', images, duration = 500, loop = 0)
