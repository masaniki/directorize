# Introduction

This package allows you to apply file linter or file translator to the directory.

If you are developing a file linter or a file translator, you might want to run it on the directory.

This package makes it possible.

Japanese document is [HERE](docs/README_JP.md).

# Installing

`pip install directorize`

# Usage

## linter example

**Case: Validate text files whether they can be translated to JSON.**

There is a large number of text files in the directory.

```
text_dir
  book01.txt
  book02.txt
  book03.txt
  ...
```

You made function `lintJson` to validate whethere it can be translated to JSON.

```
def lintJson(txtPath:Path):
  """
  Summary: Json linter. if text is invalid, it raises Exception.
  """
  with open(txtPath,mode="r",encoding="utf-8") as f:
    text=f.read()
  jsonDict=json.loads(text)
```

`direcorize.fileToError` function helps you to apply lintJson to text files in the directory.

If invalid file is found, `fileToError` funciton raises Exception based on `lintJson`.

```
import directorize

def lintJson(txtPath:Path):
  """
  Summary: Json linter. if text is invalid, it raises Exception.
  """
  with open(txtPath,mode="r",encoding="utf-8") as f:
    text=f.read()
  jsonDict=json.loads(text)

directoryPath=Path("tests/valid_txt_dir")
directorize.fileToError(directoryPath,"txt",lintJson)
```

## translator usage.

**Case: You want to translate text files in the directory to JSON files."**

You made function `translateJson` to translate plaintext to JSON.

```
def translateJson(txtPath:Path,jsonPath:Path):
  """
  Summary: translate plaintext to JSON.
  """
  with open(txtPath,mode="r",encoding="utf-8") as f:
    text=f.read()
  jsonDict=json.loads(text)
  with open(jsonPath,mode="w",encoding="utf-8") as f:
    json.dump(jsonDict,f,ensure_ascii=False,indent=2)
```

`direcorize.fileToFile` function helps you to apply `translateJson` to text files in the directory.

```
directorize.fileToFile(txtDirectory, "txt", jsonDirectory, "json", translateJson)
```

