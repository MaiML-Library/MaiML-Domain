# Changelog

このプロジェクトの重要な変更はこのファイルに記録します。
形式は [Keep a Changelog](https://keepachangelog.com/) に、バージョニングは
[Semantic Versioning](https://semver.org/) に準拠します。

MaiML-Library organization の方針により、MaiML仕様(業務ルール・シリアライズ
形式など)に影響する変更は、必ずGitHub Issue/PRでの議論を経てから、このファ
イルへの記載とあわせて行ってください。

## バージョニングポリシー

このリポジトリは `x.y.z` 形式の [Semantic Versioning](https://semver.org/)
に準拠します。`1.0.0`(2026-09-15)以降は標準的なSemVerに従い、以下の
基準でバージョンを管理します。

- **破壊的変更**(公開APIの後方互換性を壊す変更。対象範囲は
  `CONTRIBUTING.md`の「公開APIの範囲」節を参照): `x`(メジャー)を上げる。
  あわせて**GitHub の Release 機能**でリリースノートを作成する。
  Releaseを作成するとリポジトリをWatchしているメンバーに通知が届くため、
  破壊的変更を能動的に知らせる目的も兼ねる。
- **後方互換を保った機能追加**: `y`(マイナー)を上げる。
- **後方互換を保ったバグ修正**: `z`(パッチ)を上げる。
- マイナー・パッチの場合は軽量な `git tag` のみでよく、GitHub Releaseの
  作成は不要。

なお`1.0.0`に到達するまでの開発初期(`[0.1.0]`〜`[0.3.0]`)は、SemVerの
慣習に従いメジャーバージョン`x`を`0`に固定し、既存の挙動を変える変更でも
マイナー`y`を上げる運用でした。「`1.0.0`へ上げるタイミング(=正式リリース)は、
APIが安定し外部(PyMaiML等のSDK)からの利用に耐えると判断した時点とする」
としていた基準に従い、`1.0.0`をリリースしています。

## [Unreleased]

## [1.1.0] - 未定（PyMaiML 2.0.0 と同時リリース）

### Added

- `XsdDateTime`: Python の `datetime` で表せない xs:dateTime（年が 1〜9999 の
  範囲外。例: `-0001-01-01T00:00:00`、`12026-01-01T00:00:00`）を表す値クラスを
  追加しました。字句（`lexical`）と各成分を持つ不変オブジェクトで、
  `to_datetime()` で範囲内なら `datetime` に変換できます。
- `DateTimeType` / `DateTimeListType` / `ContentDateTimeListType` が、
  `datetime` に加えて `XsdDateTime` を受け付けるようにしました。`datetime` で
  表せる値は従来どおり `datetime` を使います（後方互換）。
  あわせて型ヒントを `Union[datetime, XsdDateTime]` に更新しました。

## [1.0.0] - 2026-09-15

- **正式リリース(`1.0.0`)としてバージョニングポリシーを確定しました。**
  これ以降、`maiml_domain.__all__`に列挙された全クラスのコンストラクタ
  引数・公開属性・送出例外の型がSemVer互換性保証の対象になります
  (詳細はCONTRIBUTING.mdの新設「公開APIの範囲」節を参照)。対象外
  (内部ヘルパー関数・正規表現オブジェクト・例外メッセージの文言など)
  も同節に明記しました。
- **`Development Status`分類子を`3 - Alpha`から`5 - Production/Stable`へ
  更新しました。**
- **README.md/CONTRIBUTING.mdの依存先切替の記載例を`maiml-domain>=1.0,<2.0`
  に更新しました。** `1.0.0`未満はマイナー変更が破壊的変更を意味する
  ため実質的な意味を持たなかったこの記載が、`1.0.0`到達により実際に
  使える運用手順になりました。
- コード変更はありません。`0.3.0`までの検証ロジック・型定義がそのまま
  `1.0.0`の公開APIとして確定します。

## [0.3.0] - 2026-09-14

- **`CONTRIBUTING.md`を追加しました。** [PyMaiML](https://github.com/MaiML-Library/PyMaiML)の
  `CONTRIBUTING.md`を土台に、本リポジトリの実際の性質(XSDを同梱しない、
  シリアライズ処理を持たない、実行時依存パッケージがゼロ)に合わせて
  書き直しています。MaiML-Schema-1_0が更新された際のクラス追加・修正の
  手順、新規クラスに`_StrictAttributesMixin`を必ず継承させる規約
  (外部レビュー所見10に基づく既存の修正を、今後のコントリビューションにも
  明文化したもの)、README.mdの「バリデーションの範囲」の原則をコンストラクタ
  実装時の判断基準として再掲したもの、PyPI公開順序(本リポジトリが
  SDK群より先)についての短い節、`DocumentType.signature`をあえて生の文字列
  のまま保持している設計意図とSignatureの扱い(署名の生成・検証は外部の
  署名ツールで行う)の節を含みます。README.mdの「コントリビューション」
  節から新しい`CONTRIBUTING.md`へリンクを追加しました。
- **署名済みMaiMLファイルの保存に関するルールを`CONTRIBUTING.md`の
  「Signature(電子署名)の扱い」節に追記しました。** 署名済みMaiMLを保存
  する際は、XMLの再整形・コメント削除・空白削除など、署名対象XMLの
  正準化結果を変化させる処理を行ってはならないというルールです
  ([PyMaiML](https://github.com/MaiML-Library/PyMaiML)のCONTRIBUTING.mdに
  追記した同ルールへのポインタです)。コード変更はありません。
- **署名済みMaiMLの保存ルールを、MaiML-Signer(外部の署名ツール)の
  README記載内容を踏まえて拡充しました。** 改行コード(CRLF/LF)の変換や
  属性の並び替えも正準化結果に影響することを`CONTRIBUTING.md`に追記
  しています(詳細はPyMaiML側のCONTRIBUTING.mdを参照)。コード変更は
  ありません。

- **外部レビュー(`MaiML_Domain_PyMaiML_required_fixes.md`)で指摘された、
  `property.py`のスカラー`value`/リスト`values`要素に対する字句検証の
  欠落を修正しました。** 【高】`IntType(value="not-an-int")`や
  `BooleanType(value="yes")`のような型不正な値が、これまでは無検証で
  構築できてしまっていました。各スカラー/リスト型に`_value_types`
  (許容するPython型)を宣言する仕組みを追加し、UncertaintyBaseTypeの
  `_check_value()`で一括検証するようにしました。整数系(`IntType`/
  `LongType`/`ShortType`/`ByteType`/`UnsignedInt`/`UnsignedLong`/
  `UnsignedShort`/`UnsignedByteType`)は`bool`を明示的に拒否した上で
  xs:byte〜xs:unsignedLongそれぞれのXSD字句範囲(例:
  xs:byte は -128〜127)も検証します。`UuidType`はUUIDの正規表現パターン
  (`simple_types.UUID_PATTERN`)も検証します。`DecimalType`は`Decimal`と
  `int`(xs:decimalの字句空間に整数も含まれるため)を受け付けます。
- **同レビューで指摘された、`properties`/`contents`/`uncertainties`
  リスト属性の要素型検証の欠落も修正しました。** 【高】
  `properties=[object()]`のような不正な要素を含むリストが、これまでは
  無検証で構築できてしまっていました。`maiml-property.xsd`の
  `property`/`content`/`uncertainty`要素の型宣言
  (`propertyBaseType`/`contentBaseType`/`uncertaintyBaseType`)どおりに、
  各要素が`PropertyBaseType`/`ContentBaseType`/`UncertaintyBaseType`の
  インスタンスであることを構築時に検証する`_check_list_element_types()`
  を追加し、`_ScalarPropertyBase`/`_PropertyListBase`/`_ContentListBase`
  の3箇所から呼び出しています。
- **`ContentBaseType.id`/`ref`の空文字許容を、`HasIdAttributeType.id`と
  同じ拒否に統一しました。** 【中】どちらも`maiml-property.xsd`/
  `maiml-helper.xsd`上は`xs:ID`/`xs:IDREF`(xs:NCName由来、空文字を
  許容しない)ですが、`ContentBaseType`側だけ検証が抜けていました。
- **`property.py`の3箇所(`_ScalarPropertyBase`/`_PropertyListBase`/
  `_ContentListBase`)に重複していた`encryption`と平文フィールドの
  排他チェックを、共通ヘルパー`_check_encryption_exclusive()`へ
  抽出しました。** 【中】保守性向上のリファクタリングで、挙動は
  変わりません。
- **README.md / `maiml_domain/README.md`を現行実装に合わせて更新しました。**
  【低】`simple_types.py`のクラス一覧に`DateTimeFormatString`が、
  `core.py`のクラス一覧に`EncryptionType`が、それぞれ抜けていたのを
  追加しました。`property.py`のリスト型数の記載
  (誤:「リスト型(property/content)各24種」)を実際の内訳
  (property側23種・content側22種)に修正しました。

- **`MaiML_Domain_new_required_fixes.md`(前回修正のレビュー)で指摘
  された、`DecimalType`/`DecimalListType`/`ContentDecimalListType`が
  非有限値を拒否しない問題を修正しました。** 【高】`xs:decimal`は
  `xs:float`/`xs:double`と異なりNaN/Infinity/-Infinityを値空間に含まない
  ため、`Decimal("NaN")`のような値は本来Domainオブジェクトとして構築
  できてはならない。`_check_value_extra()`に`Decimal.is_finite()`に
  よるチェックを追加した(`int`は常に有限なので対象外)。
- **前回修正で追加した検証(スカラー`value`の型検証、integer系値域検証、
  UUID字句検証、`properties`/`contents`/`uncertainties`要素型検証、
  `ContentBaseType.id`/`ref`空文字拒否、encryption/平文排他チェック)に
  対する専用回帰テストを追加しました。** 【高】これまでは
  `tests/build_sample_maiml.py`による正常系の疎通確認のみで、上記の
  検証ロジックを直接固定するテストが無く、将来の`property.py`
  リファクタリングで検証が意図せず失われても気付けない状態だった。
  `tests/test_property_validation.py`(新規)へ33件のテストを追加
  (本項目のDecimal非有限値チェックを含む)。
- **README.mdの「バリデーションの範囲」の記載を、現在の実装範囲に
  合わせて調整しました。** 【中〜低】旧文言は「`simpleType`の字句上の
  制約など」を検証すると読め、全simpleTypeの字句制約を完全に保証して
  いるように誤解されかねなかった。実際には`xs:ID`/`xs:IDREF`の
  NCName字句制約・`xs:QName`・`xs:language`などはPython型の確認に
  留まっている旨を明記し、対応範囲を広げる場合は別Issueとして切り出す
  ことを推奨する一文を追加した。

- **`MaiML_Domain_XSD_builtin_validation_policy.md`に基づき、
  MaiML-Domain/PyMaiMLの検証責務境界を明文化し、`xs:ID`/`xs:IDREF`/
  `xs:QName`/`xs:language`のローカルな字句検証を追加しました。**
  責務境界を「単一のDomainフィールドまたは単一オブジェクトのみから
  判定でき、XML namespace contextや他オブジェクトとの関係を必要と
  しない制約」と確定し、README.mdの「バリデーションの範囲」へXSD
  built-in型ごとの責務表とともに反映、CONTRIBUTING.mdの該当節からも
  参照するようにしました。あわせて以下のローカル字句検証を実装:
  - `xs:ID`/`xs:IDREF`: NCName字句制約(`IdType`/`IdRefType`/
    `IdRefListType`/`ContentIdRefListType`、および
    `HasIdAttributeType.id`/`ContentBaseType.id`/`ref`)。文書内一意性・
    参照先解決は引き続きPyMaiMLの責務。
  - `xs:QName`: prefix:localの構文チェック(各部がNCName、コロンは
    高々1つ)を`QualifiedNameType`/`QualifiedNameListType`/
    `ContentQualifiedNameListType`へ追加。prefix→namespace URI解決は
    引き続きPyMaiMLの責務(MaiML-Domainへnamespace管理を持ち込まない)。
  - `xs:language`: XSD自体のパターンfacet(`[a-zA-Z]{1,8}(-[a-zA-Z0-9]
    {1,8})*`)による構文チェックを`LanguageType`/`LanguageListType`/
    `ContentLanguageListType`へ追加。実在する言語コードかの意味検証は
    対象外。

  各項目に対する正常系・異常系の回帰テストを`tests/test_property_
  validation.py`へ25件追加しました。`xs:token`のwhiteSpace正規化と
  `xs:anyURI`は、ポリシー文書の推奨どおり必要性を確認してから別途
  検討する対象として今回は対応していません。

- **`MaiML_Domain_XSD_builtin_validation_review_followup.md`(前回対応の
  レビュー)で指摘された2点に対応しました。**
  - 【HIGH】`UncertaintyBaseType.key`(全property/content共通のxs:QName
    属性)に`_check_qname_lexical()`を適用しました。これまでは空文字
    チェックのみで、`m.StringType(key="a:b:c", value="x")`のような
    不正なQNameをkeyへ指定できてしまっていました。prefixが実際に
    namespace URIへ解決できるかは引き続きPyMaiMLの責務のままです。
  - 【MEDIUM】`NCNAME_PATTERN`をXML NameStartChar/NameChar productionの
    astral-plane範囲(`#x10000-#xEFFFF`)まで完全対応させました。
    Pythonの`str`/`re`は元々Unicodeコードポイント単位で動作するため、
    文字クラスに`\U0001xxxx`形式の範囲を追加するだけで特別な処理は
    不要でした(従来のコメントにあった「実装が煩雑」という判断は
    誤りだったため修正しています)。

  上記2点の正常系・異常系回帰テストを`tests/test_property_validation.py`
  へ13件追加しました(計82件)。

- **README.mdの「MaiML-Libraryにおける位置づけ」節の記載を更新しました。**
  MaiML-DomainとPyMaiMLそれぞれの役割を一文で説明する紹介文
  (「JIS K 0200 / MaiML XSDに対応する、言語SDK共通のドメインモデル。
  MaiMLの構造・型・ローカル制約を表現する。」など)を箇条書きの冒頭に
  追加しました。コード変更はありません。

## [0.2.0] - 2026-09-08

### Added
- `EncryptionType`(`maiml_domain.core`)を追加し、`globalObjectContentGroup` および
  全 property/content 型が持つ `encryptionGroup`(暗号化コンテンツの選択肢)をサポート。
- `GlobalObjectContent` と property/content 型の共通基底(`UncertaintyBaseType`)に
  `encryption` フィールドを追加。平文フィールド(value/description/uncertainty/property/content)
  との同時指定は `ValueError` になる(XSD の `xs:choice` に対応)。

### Changed
- スカラー型 23 種(`StringType` 〜 `LanguageType`)を `_ScalarPropertyBase` /
  `_NumericScalarPropertyBase` の共通基底クラスに整理し、重複コードを削減
  (`property.py`: 840 行 → 522 行)。
- `DateTimeFormatString` のバリデーションを、`maiml-simpleTypes.xsd` の
  `dateTimeFormatStringType` パターン(`YYYY-MM-DDThh:mm:ss(\.s+)?(TZD)?` という
  リテラルプレースホルダ表記)に忠実な実装に修正。従来はマッチしない値も
  無検証で受理されていた。

### Removed
- 未使用のデッドコード(`_make_property_type` / `_make_content_type` / `_common_fields`)
  を `property.py` から削除。
- `simple_types.py` の未使用・誤エスケープだった `DecimalFormatString._PATTERN`、
  未使用 import(`NewType`)を削除。
- リポジトリ内の `.DS_Store` / `__pycache__` / 未完成の DDD スキャフォールド
  (`maiml_domain/maiml/` 以下)を整理。

### Fixed
- `maiml_domain`の全クラス(`@dataclass`のもの・独自`__init__`のものいずれも)
  へ`_StrictAttributesMixin`(`maiml_domain.core`)を追加。未宣言の属性名への
  代入を`AttributeError`で拒否するようになった(**破壊的変更**:
  従来は`results.insertions = [...]`のような、本来`results.content.insertions`
  であるべき代入も無検証で成功し、書き出し側が読まない属性名のため値が
  静かに失われていた。外部レビュー所見10)。宣言済み属性名は
  `@dataclass`なら`dataclasses.fields(cls)`、それ以外は`cls.__mro__`上の
  全`__init__`のパラメータ名の和集合(サブクラスが独自の`__init__`で
  親クラスより狭いシグネチャを持ちつつ`super().__init__(...)`経由で
  親のパラメータ名の属性を設定するケース(例:`PropertyListType`は
  自身の`__init__`に`values`引数を持たないが、`_PropertyListBase.__init__`
  経由で`self.values`を設定する)を誤って弾かないよう、`cls.__init__`単体
  ではなくMRO全体を見る)から自動的に判定するため、既存クラスへの
  個別の追記は不要。アンダースコア始まりの属性名(`HasIdAttributeType`の
  `_id`など、内部実装用)は常に許可する。`copy.deepcopy()`は
  `__setattr__`を経由しない標準の再構築経路のため影響を受けないことを
  確認済み(回帰テストあり)。回帰防止テストを`tests/test_strict_attributes.py`
  に11件追加(このリポジトリ初のpytestテストスイート。開発用依存に
  `pytest`を追加)。

## [0.1.0] - 初期バージョン

- MaiML の各 XSD に対応したドメインクラス一式(`document` / `protocol` / `data` /
  `eventLog` / `pnml` / `core` / `refTypes` / `simpleTypes` / `property`)を実装。
