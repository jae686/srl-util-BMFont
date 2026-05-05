import sys
import struct, os

def conv(file):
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
    extractChars(data, folderPath+ "\\" + bitmapFilename)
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

def extractChars(data, bitmapFilename):
    chars = data["chars"]
    for char in chars:
        charData = getCharData(char)
        extractCharFromBitmap(charData, bitmapFilename)
    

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

def extractCharFromBitmap(charData, bitmapFilename):
    from PIL import Image
    if charData['id'] == 32: # if the char is a space, skip it
        return None
    print("Extracting char ", charData["id"], " from bitmap ", bitmapFilename)
    print("Char data: ", charData)
    img = Image.open(bitmapFilename)
    charImg = img.crop((charData["x"], charData["y"], charData["x"] + charData["width"], charData["y"] + charData["height"]))
   # charImg.convert("Palette") # convert to palette mode
    #extract folder path from the file path
    folderPath = os.path.dirname(bitmapFilename)
    charImg.save(f"{folderPath}\\{charData['id']}.tga") # save the char image as a tga file with the char id as the filename
    return charImg


def main(inp):
    """ função que executa a funcionalidade pretendida... """
    
    match inp[1] :
        case "convert" : 
            conv(inp[2])
        case _:
            print("Comando não reconhecido - ", inp[1] )
            print("Usage: srl-util-BMFont.py convert <file>")
            return 
if __name__ == "__main__": # ...se for chamada na linha de comando...
    main(sys.argv)