#!/usr/bin/env python3
"""One-time helper: downloads every remotely-hotlinked image used by build.py
into assets/images/ so the site no longer depends on the old Wix CDN or any
external host. Re-run any time IMGS/LOGO/ICON change to refresh local copies.
"""
import os
import urllib.request

OUT = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(OUT, "assets", "images")
os.makedirs(DEST, exist_ok=True)

WIX = "https://static.wixstatic.com/media"

def wix_url(mid, w, h, mode="fill"):
    return f"{WIX}/{mid}/v1/{mode}/w_{w},h_{h},al_c,q_90/img.jpg"

# name -> (source url, target filename)
DOWNLOADS = {
    "logo-black": (f"{WIX}/b5aa6b_47a8b9aa333b4b3ea3edca6f160bc6c1~mv2.png/v1/crop/x_686,y_1524,w_1145,h_434/fill/w_664,h_252,al_c,q_90/logo.png", "logo-black.png"),
    "icon": (f"{WIX}/b5aa6b_9862f7be4a084a93b9057b868cd53969~mv2.png/v1/fill/w_192,h_192,al_c,q_90/icon.png", "icon.png"),
    "sunnybrook-logo": ("https://sunnybrook.ca/wp-content/uploads/2025/08/cropped-SB_Logo_rgb_2x.png", "sunnybrook-logo.png"),

    "team-roy-fallback":   (wix_url("b5aa6b_623119d8505e496abdcb89063c0ff409~mv2.png", 900, 980), "team-roy-fallback.jpg"),
    "team-daniel":         (wix_url("b5aa6b_abdbc95ce20148f5a23d87997010bb16~mv2.png", 900, 980), "team-daniel.jpg"),
    "team-judy":           (wix_url("b5aa6b_c2edf49d56514701bfe4cd39d6dc8fa7~mv2.jpg", 900, 980), "team-judy.jpg"),
    "team-madeleine":      (wix_url("b5aa6b_762483d12de44f9fbef08d3a1cf0d435~mv2.jpg", 900, 980), "team-madeleine.jpg"),
    "team-hero":           (wix_url("b5aa6b_53aa6197920d4186b6025e8981c58ca9~mv2.jpg", 1800, 900), "team-hero.jpg"),

    "chapter-queens":      (wix_url("b5aa6b_97e3aaf0f1c7475da4895e8b1d5c8e02~mv2.jpeg", 900, 560), "chapter-queens.jpg"),
    "chapter-kw":          (wix_url("b5aa6b_8a827321ba1549e9ac734fb847d2e78b~mv2.jpeg", 900, 560), "chapter-kw.jpg"),
    "chapter-yorkschool":  (wix_url("b5aa6b_00ef5f8a01a14f85aab150282d745c5f~mv2.jpg", 900, 560), "chapter-yorkschool.jpg"),
    "chapter-yorkmills":   (wix_url("b5aa6b_0573ab1373db4e208c85189b029b3f41~mv2.jpg", 900, 560), "chapter-yorkmills.jpg"),
    "chapter-earlhaig":    (wix_url("b5aa6b_f60cb21e65e249b08bc75dbd4fda27c0~mv2.jpg", 900, 560), "chapter-earlhaig.jpg"),
    "chapter-ucc":         (wix_url("b5aa6b_3b012737678b400bae8036f9fc5916d7~mv2.jpg", 900, 560), "chapter-ucc.jpg"),
    "chapter-stjohn":      (wix_url("b5aa6b_391d511d34e640fa97a7e4632c5bd330~mv2.png", 900, 560), "chapter-stjohn.jpg"),
    "chapter-standrews":   (wix_url("b5aa6b_dd559ab707dd42338da7d7ae73dd447d~mv2.jpg", 900, 560), "chapter-standrews.jpg"),
    "chapter-branksome":   (wix_url("b5aa6b_2e1389a143f44ed0a4fa4458479429e7~mv2.jpg", 900, 560), "chapter-branksome.jpg"),
    "chapter-abbeypark":   (wix_url("b5aa6b_46d8bafaa9ea4f4fbd859da25f1cad2d~mv2.jpg", 900, 560), "chapter-abbeypark.jpg"),
    "chapter-wlmac":       (wix_url("b5aa6b_d59a748bcf634099a8fae1a120dce6de~mv2.jpg", 900, 560), "chapter-wlmac.jpg"),

    "home-bakesale":       (wix_url("b5aa6b_08a1e4a1513f45bb9cb77b7ba3c72aeb~mv2.jpg", 900, 1000), "home-bakesale.jpg"),
    "home-threeboys":      (wix_url("b5aa6b_e67649532b454fcaae0178cee9e56347~mv2.png", 900, 1000), "home-threeboys.jpg"),
    "home-conference":     (wix_url("b5aa6b_5f0d56bd49f24b219e0bec4decbc693a~mv2.png", 900, 1000), "home-conference.jpg"),
    "home-podium":         (wix_url("b5aa6b_5d190a76b9ea4cdb9c1ad726939ec5c1~mv2.jpg", 1800, 860), "home-podium.jpg"),
    "about-cycs-hero":     (wix_url("b5aa6b_e490921eedcd47b6b86c3d8186f239c5~mv2.jpg", 1800, 800), "about-cycs-hero.jpg"),

    "hl-coffeehouse-1":    (wix_url("b5aa6b_0c7579cbce124e0e9ef5a180b8eb0970~mv2.png", 1600, 900), "hl-coffeehouse-1.jpg"),
    "hl-coffeehouse-2":    (wix_url("b5aa6b_9fe6a1b027d046f3a45418a608e6d668~mv2.jpg", 1600, 900), "hl-coffeehouse-2.jpg"),
    "hl-coffeehouse-3":    (wix_url("b5aa6b_bd22ea047a95461b95817d17c5ef869c~mv2.jpg", 1600, 900), "hl-coffeehouse-3.jpg"),

    "hl-nuitebleue2024-1": (wix_url("b5aa6b_be3ded42ef574d6cb9612693fb1dd5fa~mv2.png", 1600, 900), "hl-nuitebleue2024-1.jpg"),
    "hl-nuitebleue2024-2": (wix_url("b5aa6b_28c1d11ad2bb4349ae5913e55fa3b0a1~mv2.png", 1600, 900), "hl-nuitebleue2024-2.jpg"),
    "hl-nuitebleue2024-3": (wix_url("b5aa6b_6bd8949747b1418b80e6eb22fd0280e7~mv2.png", 1600, 900), "hl-nuitebleue2024-3.jpg"),

    "hl-cycs-1":           (wix_url("b5aa6b_749fd513930d418a83323d2eef9f9b01~mv2.jpg", 1600, 900), "hl-cycs-1.jpg"),
    "hl-cycs-2":           (wix_url("b5aa6b_1fd662fe98084d008d87eb948dc62c4d~mv2.jpg", 1600, 900), "hl-cycs-2.jpg"),
    "hl-cycs-3":           (wix_url("b5aa6b_a5494710cc134ecdbb489007068ee393~mv2.jpg", 1600, 900), "hl-cycs-3.jpg"),

    "hl-kwconcert-1":      (wix_url("b5aa6b_008bfb0e283a488985c51a82db943127~mv2.jpg", 1600, 900), "hl-kwconcert-1.jpg"),
    "hl-kwconcert-2":      (wix_url("b5aa6b_3661f012973948729a4f0f22545746c2~mv2.png", 1600, 900), "hl-kwconcert-2.jpg"),
    "hl-kwconcert-3":      (wix_url("b5aa6b_b678bbb7819e4080a7f0070059232190~mv2.png", 1600, 900), "hl-kwconcert-3.jpg"),

    "hl-delmanor-1":       (wix_url("b5aa6b_86a9ce43bb9c417b9cd23024f06a4225~mv2.jpg", 1600, 900), "hl-delmanor-1.jpg"),
    "hl-delmanor-2":       (wix_url("b5aa6b_f284b4f6efd94485918c7196a744a793~mv2.jpg", 1600, 900), "hl-delmanor-2.jpg"),
    "hl-delmanor-3":       (wix_url("b5aa6b_0855b11f1b264f2bb62a67b9189d9d58~mv2.jpg", 1600, 900), "hl-delmanor-3.jpg"),

    "hl-nuitebleue2023-1": (wix_url("b5aa6b_654d857ef79447a48163c26fb2fd4392~mv2.jpg", 1600, 900), "hl-nuitebleue2023-1.jpg"),
    "hl-nuitebleue2023-2": (wix_url("b5aa6b_9c81ea6d2de748b7b0400c5324012bab~mv2.jpg", 1600, 900), "hl-nuitebleue2023-2.jpg"),
    "hl-nuitebleue2023-3": (wix_url("b5aa6b_eb4ef9484eb3452bb27fb3412ed08c92~mv2.jpg", 1600, 900), "hl-nuitebleue2023-3.jpg"),
}

if __name__ == "__main__":
    ok, fail = 0, 0
    for key, (url, filename) in DOWNLOADS.items():
        dest = os.path.join(DEST, filename)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r, open(dest, "wb") as f:
                f.write(r.read())
            ok += 1
        except Exception as e:
            print("FAILED", key, url, e)
            fail += 1
    print(f"downloaded {ok} images, {fail} failed, into {DEST}")
