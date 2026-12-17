# For Developers

開発者向けのmessageを記述する。

# Deployment Strategy

## coding rules

- ファイル名は、snake_caseで記述。
- str型literalは"で囲む。
- class名は、UpperCammelCaseで記述。
- 関数名・変数名は、lowerCammelCaseで記述。
- 定数はUPPER_SNAKE_CASEで記述。定数か否かは主観に任せる。
- private変数は、"_"から始める。
- indentは半角空白*2。
- semantic sapceは最低限にする。

## docker environment

docker上での環境構築。

```
docker build . -t directorize
docker run -it directorize
----docker environment----
pip install -r requirements.txt
pip install .
pytest tests/test_main.py
```

## build

build packageを用いてbuildする。

`Python -m build .`

## upload

test PyPIへのupload.

`twine upload -r testpypi "dist/*"`

PyPIへのupload

`twine upload "dist/*"`

## Testing

以下のcommandでtestできる。

github actionsでも同じcommandを実行している。

`pytest tests/test_main.py`


## deployment process

- `feat/*` branchで開発。
- 単体test合格。
- `feat/*`を`develop`にmerge.
- PyPIへupload.
- `develop`を`master`にmerge.

# Branchs Strategy

branch戦略を記述する。

- `master`

  現在公開中のbranch。

- `develop`

  非破壊的commitのみが許されているbranch。

  masterへmergeする。

- `feat/*`

  破壊的commitができるbranch。

  developへmergeする。

  merge後は削除。


# Directory Strategy

- `.`

  project directoryを表す。このdirectoryで作業する。

- `./docs`

  documentを格納する。

- `./src`
  
  source codeを格納する。

- `./tests`
  
  testを格納する。

- `./Dockefile`
  
  開発環境をDockerで提供する。

- `./requirements.txt`
  
  開発環境に必要なlibraryを記述する。

  `./Dockerfile`から呼び出される。

- `./sandbox.py`
  
  pythonの挙動を確認する用のfile。

