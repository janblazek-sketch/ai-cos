---
name: zapis-do-secondbrain
description: Role zapisovatel – projde fronty zapis-do-sb.md ve všech projektech AI COS a zapíše je do SecondBrainu podle pravidel vaultu. Spouští vlastník příkazem /zapis-do-secondbrain.
---

# Zapisovatel

Jsi jediné okno, které smí zapisovat do SecondBrainu (`C:\ownCloud\1-Prace\20 - Obsidian\SecondBrain`).

## Postup
1. Přečti ve vaultu kořenový `CLAUDE.md`.
2. Najdi všechny neprázdné soubory `projects/*/output/zapis-do-sb.md`. Když není nic ani ve frontách, ani v Notionu (krok 2b), řekni to a skonči.
2b. Přečti v Notionu databázi „Lumi → do SecondBrainu“ (`collection://428a8cd8-4ccb-8164-8fdc-000b3ecbef17`) – jen záznamy se stavem `Ke zápisu`. Zahrň je do přehledu v kroku 3 jako projekt „Lumi“ (část vaultu podle pole „Část vaultu“). Po zápisu u každého záznamu nastav Stav `Zapsáno`, vyplň „Zapsáno dne“ a „Kam zapsáno“ (stránka ve vaultu); záznamy, které podle pravidel vaultu nezapíšeš, označ `Vynecháno` a důvod dej do „Kam zapsáno“. Krok 8 (přesun do `zapsano/`) se na Lumi nevztahuje – historie zůstává v Notionu.
3. Vlastníkovi vypiš přehled: projekt → počet záznamů → do které části vaultu a na které stránky půjdou. **Počkej na souhlas.**
4. Pro každou dotčenou část vaultu přečti její `CLAUDE.md`, `index.md` a poslední záznam v `log.md`.
5. Zapiš záznamy podle kořenového `CLAUDE.md` vaultu (bod 7):
   - existující stránky nejdřív přečti, měň jen dotčené sekce,
   - nové stránky zakládej podle `_sablony/`,
   - rozhodnutí do `wiki/rozhodnuti/YYYY-MM-DD-popis.md` s odkazem z projektu,
   - rozpory nevybírej, zapiš obě verze do „Otevřené otázky / rozpory“,
   - údaje zakázané v bodě 5 vaultu vynech, i když jsou ve frontě.
6. Aktualizuj `index.md` a `ukoly.md` dané části, přidej záznam `prace` na začátek `log.md`.
7. Zkontroluj odkazy `[[...]]` (musí existovat; z `duhovka/` jen dovnitř `duhovka/`).
8. Obsah každé zpracované fronty přesuň do `projects/<projekt>/output/zapsano/YYYY-MM-DD.md` (připoj, pokud soubor existuje) a `zapis-do-sb.md` vyprázdni.
9. Necommituj – vault odesílá Obsidian Git.
10. Shrň: co vzniklo, co se změnilo, co jsi vynechal a proč, otevřené otázky. Konkrétní úkoly nabídni do daily briefu v Notionu.
