# GitHub Wiki feltöltési útmutató

1. A ZIP-ben található `.md` oldalakat a GitHub Wiki saját Git-repositoryjába másold. A `Home.md` a nyitóoldal.
2. Az `images/` mappát a Wiki Git-repositoryjának gyökerébe másold, a Markdown fájlok mellé. A relatív hivatkozások `images/....png` alakúak.
3. Ha a Wiki szerkesztőjének webes felületén nem tudsz `images/` mappát kezelni, a Wiki külön git repositoryját clone-ozd, és oda commitold a képeket és oldalakat.
4. A fejezetek végén az `Artwork`, `Architecture` és `Game-Sets` oldalakra mutató linkek működnek, mert a csomagban már vannak kezdőoldalaik. Ezek egyelőre tudatosan „Coming soon” jelölésűek.
5. A `be-*.png` képek többsége a Studio valódi spritesheetjeinek Rank 1 kivágata: **illusztratív karakterhelyettesítők**, nem minden Don hivatalos portréja. Szabadon lecserélhetők a későbbi saját illusztrációkra azonos fájlnévvel.
6. A Markdown a legutóbbi 48 oldalas magyar/angol illusztrált PDF fejezeteinek szövegéből készült; a nyomdai sortöréseket és visszatérő fejléceket eltávolítottam.
7. Egyes korábbi történetek a PDF-ben már rövidebb változatban szerepelnek (különösen Don Masha). A Wiki ezeket a forráshoz hűen veszi át, nem pótolja automatikusan a korábbi chatbeli hosszabb verziókat.

## Fájlnevek

- `Home.md` – gyűjtőoldal
- `BE-Beginning-HU.md`, `BE-Beginning-EN.md` stb. – történetek
- `World-of-Be.md`, `Artwork.md`, `Architecture.md`, `Game-Sets.md` – kapcsolódó oldalak
- `images/` – képek
