import pytest
import json
from pathlib import Path

import directorize

def lintJson(txtPath:Path):
  """
  @Summ: text fileに記述された内容がjsonか否かをcheckする関数。

  @Desc:
  - jsonに変換できない時は例外が出る。
  """
  with open(txtPath,mode="r",encoding="utf-8") as f:
    text=f.read()
  jsonDict=json.loads(text)
  print(jsonDict)
  return True

def translateJson(txtPath:Path,jsonPath:Path):
  """
  @Summ: text fileに記述された内容をjsonへ変換する関数。
  """
  with open(txtPath,mode="r",encoding="utf-8") as f:
    text=f.read()
  jsonDict=json.loads(text)
  with open(jsonPath,mode="w",encoding="utf-8") as f:
    json.dump(jsonDict,f,ensure_ascii=False,indent=2)

def test_valid_lint():
  oldDirPath=Path(r"tests/valid_txt_dir")
  directorize.fileToError(oldDirPath,"txt",lintJson)

def test_invalid_lint():
  oldDirPath=Path(r"tests/invalid_txt_dir")
  with pytest.raises(json.decoder.JSONDecodeError) as e:
    directorize.fileToError(oldDirPath,"txt",lintJson)

def test_translator():
  oldDirPath=Path(r"tests/valid_txt_dir")
  newDirPath=Path(r"tests/output_json_dir")
  expectedDirPath=Path(r"tests/expected_json_dir")
  directorize.fileToFile(oldDirPath,"txt",newDirPath,"json",translateJson)
  for expectedChildPath in expectedDirPath.iterdir():
    newChildPath=newDirPath/f"{expectedChildPath.name}"
    with open(newChildPath,mode="r",encoding="utf-8") as f:
      newJson=json.load(f)
    with open(expectedChildPath,mode="r",encoding="utf-8") as f:
      expectedJson=json.load(f)
    assert newJson==expectedJson
  

if(__name__=="__main__"):
  # validOldPath=r"tests/invalid_txt_dir/book001.txt"
  # invalidOldPath=r"tests/invalid_txt_dir/invalid_book004.txt"
  # invalidOldPath=r"tests/invalid_txt_dir/invalid_book004.txt"
  # lintJson(invalidOldPath)
  test_translator()

