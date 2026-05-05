import sys
import struct, os

def conv(file):
    print("Not implemented yet - ", file)
    return

def main(inp):
    """ função que executa a funcionalidade pretendida... """
    
    match inp[1] :
        case "convert" : 
            conv(inp[2])
        case _:
            print("Comando não reconhecido - ", inp[1] )
            return 
if __name__ == "__main__": # ...se for chamada na linha de comando...
    main(sys.argv)