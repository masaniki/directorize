
from pathlib import Path

def lintDFS(dirName:Path,ext:str,linter,*args,**kwds):
  """
  @Summ: directoryを深さ優先探索して、静的構文解析する関数。

  @Args:
    dirName:
      @Summ: 解析対象のdirectory。
    ext:
      @Summ: linterに入力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含む形式にすること。
    linter:
      @Summ: file単体を検証する関数。
      @Desc:
      - file名を引数とする関数。
      @Type: Function
  """
  dirPath=__lintFileName(dirName)
  for childPath in dirPath.iterdir():
    if(childPath.is_dir()):
      lintDFS(childPath,linter,*args,**kwds)
    else:
      if(childPath.suffix==ext):
        print(f"open: {childPath}")
        linter(childPath,*args,**kwds)
      else:
        continue


def translateDFS(oldDirName:str|Path,oldExt:str,newDirName:str|Path,newExt:str,translator,*args,**kwds):
  """
  @Summ: directoryを深さ優先探索して、別のdirectoryへ移行する関数。

  @Args:
    oldDirName:
      @Summ: 移行前のfileを格納するdirectory名。
    oldExt:
      @Summ: translatorに入力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含む形式にすること。
    newDirName:
      @Summ: 移行後のfileを格納するdirectory名。
    newExt:
      @Summ: translatorで出力するfileの拡張子。
      @Desc:
      - 拡張子は`.`を含む形式にすること。
    translator:
      @Summ: fileを加工して、別のfileを出力する関数。
      @Desc:
      - 古いfile名と新しいfile名を引数とする関数。
      @Type: Function
  """
  oldDirPath=__lintFileName(oldDirName)
  newDirPath=__lintFileName(newDirName)
  if(not newDirPath.exists()):
    Path.mkdir(newDirPath)
  for childOldPath in oldDirPath.iterdir():
    if(childOldPath.is_dir()):
      newDir=newDirPath/childOldPath.name
      translateDFS(childOldPath,newDir,translator,*args,**kwds)
    else:
      if(childOldPath.suffix==oldExt):
        newYamlFile=newDirPath/f"{childOldPath.stem}{newExt}"
        # print(f"open: {newYamlFile}")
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


