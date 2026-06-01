import sys
import struct, os

import PIL
import PIL.ImageOps

def conv(file, outDir):
    print("Not implemented yet - ", file)
    #extract the filename from that path
    filename = os.path.basename(file)
    print("Filename: ", filename)
    bitmapFilename = filename.split(".")[0] + ".png"
    print("Bitmap Filename: ", bitmapFilename) 

    #extract folder path from the file path
    folderPath = os.path.dirname(file)
    print("Folder Path: ", folderPath)
    data = loadJson(file)
    #listChars(data)
    extractChars(data, folderPath+ "\\" + bitmapFilename, outDir) # pass the outDir to the extractChars function   
    return

def loadJson(file):
    import json
    with open(file, 'r') as f:
        data = json.load(f)
        return data
    
def listChars(data):
    chars = data["chars"]
    for char in chars:
        print("Char: ", char)

def extractChars(data, bitmapFilename, outDir):
    chars = data["chars"]
    for char in chars:
        charData = getCharData(char)
        extractCharFromBitmap(charData, bitmapFilename, outDir)

def getCharData(char):
    charData = {
        "id": char["id"],
        "x": char["x"],
        "y": char["y"],
        "width": char["width"],
        "height": char["height"],
        "xoffset": char["xoffset"],
        "yoffset": char["yoffset"],
        "xadvance": char["xadvance"]
    }
    return charData

def extractCharFromBitmap(charData, bitmapFilename, outDir):
    from PIL import Image
    #if charData['id'] == 32: # if the char is a space, skip it
    #    return None
    print("Extracting char ", charData["id"], " from bitmap ", bitmapFilename)
    img = Image.open(bitmapFilename)
    charImg = img.crop((charData["x"], charData["y"], charData["x"] + charData["width"], charData["y"] + charData["height"]))
    #compute image aspect ratio
    aspectRatio = charData["width"] / charData["height"]
    #resize the image to have a width of 32 pixels, keeping the aspect ratio
    imageWidth = 64
    charImg = charImg.resize((imageWidth, int(imageWidth / aspectRatio)), Image.Resampling.NEAREST)
    
   
    #charImg.info['transparency'] = 1 # set the transparent color index to 0
    charImg = charImg.convert("RGBA").convert("P", palette=Image.ADAPTIVE, colors=2) # +1 to add the transparent color to the palette
    #charImg.apply_transparency() # apply the transparency to the image

   # custom_palette =  [0, 0, 0, 255, 255, 255, 128, 128, 128, 255, 0, 0, 0, 255, 0, 0, 255, 255, 0, 255, 0, 128, 255, 0, 128, 200, 36, 0, 128, 45, 0, 70, 3, 128, 32, 64, 0, 126, 60, 127, 200, 32, 0, 64, 128, 0, 64, 64] 
   # charImg.putpalette(custom_palette)

    print("id: ", charData["id"])
    print("char palette: ", charImg.getpalette())
    print("top left pixel: ", charImg.getpixel((0,0)))

    if charImg.getpixel((0,0)) != 0: # todo : swap the pixel colors of the whole image between palette index 0 and 1
        #swap the pixel colors of the whole image between palette index 0 and 1
        for x in range(charImg.width):
            for y in range(charImg.height):
                if charImg.getpixel((x,y)) == 0:
                    charImg.putpixel((x,y), 1)
                else:
                    charImg.putpixel((x,y), 0)

    
    #verify if outDir exists, if not create it
    if not os.path.exists(outDir):
        os.makedirs(outDir)
   
   # charImg.save(f"{outDir}\\{charData['id']}.png", transparency=1) # save the char image as a tga file with the char id as the filename
    charImg.save(f"{outDir}\\{charData['id']}.TGA", compression='rle') # save the char image as a tga file with the char id as the filename
    return charImg


def main(inp):
    """ função que executa a funcionalidade pretendida... """
    
    match inp[1] :
        case "convert" : 
            conv(inp[2] , inp[3])
        case _:
            print("Comando não reconhecido - ", inp[1] )
            print("Usage: srl-util-BMFont.py convert <file> <out dir> ")
            return 
if __name__ == "__main__": # ...se for chamada na linha de comando...
    main(sys.argv)