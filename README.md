# Seedream 5.5 prompt gallery

This README was written by the ModelTunnel team. It contains affiliate links, this draft is AI-assisted, and all images were generated with Seedream 5.5 (model id dola-seedream-5-5-261028). We ran one request per image, with no retries and no cherry-picking, so the gallery below is the full set of 16 images. This is a small one-off trial, not a benchmark.

The gallery covers one product prompt at several sizes, one reference image reused in four scenes, posters in four languages, and three styles. Each row lists the returned size, the seconds for the run (including our network and the image download), and what our gateway charged. Observed times ranged from 11.4 s to 31.0 s. Every image carries a small "AI generated" mark in the lower right corner. The files in `images/` are JPEG copies reduced to at most 1200 pixels per side; the table lists the original size.

## Gallery

### One prompt at different sizes

The exact prompt for every run in this section:

```text
Studio product photograph of a matte sage-green ceramic teapot with a round body, short spout and a pale bamboo handle, on pale travertine stone, soft window light from the left, clean beige backdrop, no text, no logo
```

| Image | Requested | Returned | Seconds | Charge |
|---|---|---|---|---|
| ![size-1536](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/size-1536.jpg) | 1536x1536 | 2048x2048 | 14.0 | $0.02625 |
| ![size-2048](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/size-2048.jpg) | 2048x2048 | 2048x2048 | 18.7 | $0.02625 |
| ![size-2880](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/size-2880.jpg) | 2880x2880 | 2880x2880 | 24.8 | $0.05925 |
| ![preset-1-5k](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/preset-1-5k.jpg) | `1.5K` | 1872x1248 | 15.7 | $0.015 |
| ![preset-1k](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/preset-1k.jpg) | `1K` | 1248x832 | 14.2 | $0.015 |

### One reference image in four scenes

With one reference image (size-1536) and the instruction to keep the teapot the same, the round body, spout, lid and green colour carried over into all four scenes. Without a reference, the same text prompt produced a visibly different handle joint and body shape each time. This teapot has no logo or label. Products with printed text are harder: check every label, because the model can change it or add text.

| Image | Reference | Returned | Seconds | Charge |
|---|---|---|---|---|
| ![ref-cafe](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/ref-cafe.jpg) | yes | 2048x2048 | 18.5 | $0.03225 |
| ![ref-picnic](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/ref-picnic.jpg) | yes | 2048x2048 | 19.2 | $0.03225 |
| ![ref-snow](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/ref-snow.jpg) | yes | 2048x2048 | 17.9 | $0.03225 |
| ![ref-shelf](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/ref-shelf.jpg) | yes | 2048x2048 | 16.5 | $0.03225 |

`ref-cafe`:

```text
Keep the teapot from the reference image exactly the same in shape, color and handle. Change only the scene: a wooden cafe table on a rainy evening, warm lamp light
```

`ref-picnic`:

```text
Keep the teapot from the reference image exactly the same in shape, color and handle. Change only the scene: a picnic blanket on grass in bright midday sun
```

`ref-snow`:

```text
Keep the teapot from the reference image exactly the same in shape, color and handle. Change only the scene: a snowy windowsill at dawn, cool blue light
```

`ref-shelf`:

```text
Keep the teapot from the reference image exactly the same in shape, color and handle. Change only the scene: a white shop shelf between two plain stacked bowls, even light
```

### Text in four languages

| Image | Language | Returned | Seconds | Charge |
|---|---|---|---|---|
| ![text-en](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/text-en.jpg) | English | 2048x2048 | 15.1 | $0.02625 |
| ![text-ja](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/text-ja.jpg) | Japanese | 2048x2048 | 11.4 | $0.02625 |
| ![text-ko](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/text-ko.jpg) | Korean | 2048x2048 | 13.9 | $0.02625 |
| ![text-zh](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/text-zh.jpg) | Chinese | 2048x2048 | 28.5 | $0.02625 |

`text-en`:

```text
Minimal poster, deep green background, large cream lettering that reads exactly "WINTER TEA", small line below that reads "Dec 24 to Jan 6", a simple teapot line drawing
```

`text-ja`:

```text
ミニマルなポスター、深緑の背景、クリーム色の大きな文字で正確に「冬のお茶」、その下に小さく「十二月の新作」、急須の線画
```

`text-ko`:

```text
미니멀 포스터, 짙은 초록 배경, 크림색 큰 글씨로 정확히 "겨울 차", 그 아래 작은 글씨로 "12월 신메뉴", 찻주전자 선화
```

`text-zh`:

```text
极简海报，深绿色背景，奶油色大字准确写着“冬日茶”，下方小字“十二月新品”，一只茶壶的线描
```

### Styles

| Image | Style | Returned | Seconds | Charge |
|---|---|---|---|---|
| ![style-flatlay](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/style-flatlay.jpg) | flat lay | 2048x2048 | 20.2 | $0.02625 |
| ![style-watercolor](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/style-watercolor.jpg) | watercolor | 2048x2048 | 22.5 | $0.02625 |
| ![style-isometric](https://raw.githubusercontent.com/himodeltunnelai/seedream-5-5-prompt-gallery/main/images/style-isometric.jpg) | isometric | 2048x2048 | 31.0 | $0.02625 |

`style-flatlay`:

```text
Overhead flat lay of a matte sage-green ceramic teapot with a round body, short spout and a pale bamboo handle with two small cups, loose tea leaves and a linen cloth, soft daylight, no text
```

`style-watercolor`:

```text
Loose watercolor illustration of a matte sage-green ceramic teapot with a round body, short spout and a pale bamboo handle on white paper, visible brush strokes, no text
```

`style-isometric`:

```text
Isometric 3D illustration of a tiny tea shop with a matte sage-green ceramic teapot with a round body, short spout and a pale bamboo handle on the counter, pastel colors, no people, no text
```

## What went wrong

The English poster came out with "WINTER TEA" and "Dec 24 to Jan 6" as asked, and the Japanese poster was correct. Two other text runs had small errors, and one size setting did not behave as requested.

- **Korean small line:** the headline "겨울 차" was correct, but the small line came out as "12月 신메뉴" instead of the requested "12월 신메뉴". The model used the Chinese character 月 where the prompt asked for 월. Proofread small text.
- **Extra seals:** the Chinese main text was correct, but the model added two small seals, 冬至 and 冬月, that nobody asked for.
- **Size:** every request for 1536x1536 came back as 2048x2048 and was charged at the 2K price. This was a fault in our own gateway. We fixed it later on 2026-12-24, and a 1536x1536 request now returns 1536x1536 at $0.015. The table keeps what we were charged during the trial. You can also send size "1.5K" or "1K"; the model then picks the aspect ratio (ours came back 3:2) unless the prompt describes it.

## Run it yourself

`generate.py` reads `MODELTUNNEL_API_KEY` from the environment, builds the requests, and prints the planned cost without sending anything. Add `--run` to send the requests.

```bash
export MODELTUNNEL_API_KEY="your key"
python3 generate.py          # prints the planned cost
python3 generate.py --run    # sends the requests
```

The API endpoint is below. The page linked at the end of this README can be read without an account.

```text
POST https://modeltunnel.ai/v1/images/generations
Authorization: Bearer key
```

The JSON body takes `model`, `prompt`, `size`, `n`, `response_format` set to `"b64_json"`, and `image` (a data URL or URL) when a reference image is used.

## License

The prompts and the script are released under the MIT license.

https://modeltunnel.ai/go/seedream?ref=G2PC6AE4&ch=gh_gallery
