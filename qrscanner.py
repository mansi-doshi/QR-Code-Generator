import qrcode
myqr = qrcode.make("") #give the link or text you want to convert to QR code
myqr.save("myqr.png" )