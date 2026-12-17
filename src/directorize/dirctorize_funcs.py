
from pathlib import Path

def fileToError(dirName:Path,ext:str,linter,*args,printMode:bool=False,**kwds):
  """
  @Summ: fileを入力して例外を出す関数の拡張。

  @Args:
    dirName:
      @Summ: 解析対象のdirectory。
    ext:
      @Summ: linterに入力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含まない形式にすること。
    linter:
      @Summ: file単体を検証する関数。
      @Desc:
      - file名を引数とする関数。
      @Type: Function
    printMode:
      @Summ: 実行過程を標準出力する時にtrue.
      @Default: false
  """
  dirPath=__lintFileName(dirName)
  for childPath in dirPath.iterdir():
    if(childPath.is_dir()):
      fileToError(childPath,linter,*args,printMode=printMode,**kwds)
    else:
      if(childPath.suffix==f".{ext}"):
        if(printMode):
          print(f"open: {childPath}")
        linter(childPath,*args,**kwds)
      else:
        continue


def fileToFile(oldDirName:str|Path,oldExt:str,newDirName:str|Path,newExt:str,translator,*args,printMode:bool=False,**kwds):
  """
  @Summ: fileを入力して、fileを出力する関数の拡張。

  @Args:
    oldDirName:
      @Summ: 移行前のfileを格納するdirectory名。
    oldExt:
      @Summ: translatorに入力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含まない形式にすること。
    newDirName:
      @Summ: 移行後のfileを格納するdirectory名。
    newExt:
      @Summ: translatorで出力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含まない形式にすること。
    translator:
      @Summ: fileを加工して、別のfileを出力する関数。
      @Desc:
      - 古いfile名と新しいfile名を引数とする関数。
      @Type: Function
    printMode:
      @Summ: 実行過程を標準出力する時にtrue.
      @Default: false
  """
  oldDirPath=__lintFileName(oldDirName)
  newDirPath=__lintFileName(newDirName)
  if(not newDirPath.exists()):
    Path.mkdir(newDirPath)
  for childOldPath in oldDirPath.iterdir():
    if(childOldPath.is_dir()):
      newDir=newDirPath/childOldPath.name
      fileToFile(childOldPath,newDir,translator,*args,printMode=printMode,**kwds)
    else:
      if(childOldPath.suffix==f".{oldExt}"):
        newYamlFile=newDirPath/f"{childOldPath.stem}.{newExt}"
        if(printMode):
          print(f"open: {newYamlFile}")
        translator(childOldPath,newYamlFile,*args,**kwds)
      else:
        continue

def __lintFileName(filename:str)->Path:
  """
  @Summ: file名の型確認する関数。

  @Args:
    filename:
      @Summ: path名。
      @Type: Str
  """
  if(isinstance(filename,Path)):
    return filename
  elif(type(filename)==str):
    filePath=Path(filename)
    return filePath
  else:
    raise TypeError(f"`{filename}` should be str or Path type.")


