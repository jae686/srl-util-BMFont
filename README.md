# srl-util-BMFont
Tool to convert BMFont files for use on [SRL](https://github.com/ReyeMe/SaturnRingLib) projects , using my [`fonts.hpp`](https://github.com/jae686/VI-SAT-003/blob/main/src/fonts.hpp) class.

## Usage

Go to [SnowB Bitmap Font Generator](https://snowb.org/).

Generate the font file and export as `MBFont JSON`.

This will create a json file and a png file.

Get those files into a folder and run the python script :

```bash
python.exe srl-util-BMFont.py convert <file> <out dir>
```

The output will be a series of TGA files, named `XX.tga`, where XX is the character ASCII code.

On your SRL project, pur this files on `cd/data/FONT` folder.

To print a string, use the `PrintString(const char* s, Fxp x, Fxp y, Fxp spacing, Fxp scale, Fxp angle, uint16_t paletteSelect = -1)` method.

To see an example of this, see [here](https://github.com/jae686/VI-SAT-003/blob/party-version/src/scene.hpp#L209)
