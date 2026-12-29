# Woojin Flow

https://woojinflow.github.io 의 원본입니다. [Hugo](https://gohugo.io/)와 [Blowfish](https://blowfish.page/) 테마로 만듭니다.

- 한글 글: `content/ko/posts/글이름/index.md`, 영어 글: `content/en/posts/글이름-en/index.md`
- 두 언어의 글은 앞부분의 `translationKey`를 같게 적으면 서로 이어집니다.
- 표지: 글 폴더의 `feature.png` (1200x630), 본문 그림: `assets/img/posts/글이름/`
- `main`에 올리면 GitHub Actions가 만들어 공개합니다.

내 컴퓨터에서 보기: `git clone --recurse-submodules` 로 받은 뒤 `hugo server`
