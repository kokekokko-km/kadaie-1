# kadaie-1

`pdb_seqres.txt.gz` を読み込み、配列長が指定カットオフ以下のレコードの割合を表示する CLI パッケージです。

## Install

```bash
pip install kadaie-1
```

GitHub リポジトリから直接入れる場合:

```bash
pip install git+https://github.com/YOUR_GITHUB_ID/kadaie-1.git
```

## Usage

```bash
kadaie_1 -i pdb_seqres.txt.gz -l 100
```

出力例:

```text
19.570350
```

この値は「残基数 100 以下の割合 (%)」です。
