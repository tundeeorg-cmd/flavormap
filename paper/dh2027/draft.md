# The State's Dish, the Web's Recipe, the Home Kitchen: How Far Apart Are Thailand's Records of Regional Food?

Jenissa Vichiansin — International School Bangkok · github.com/tundeeorg-cmd/flavormap

## 1. The kitchen

My grandmother and I made *som tam pla ra*. We shredded the papaya by knife into thick, uneven strands, unlike photos online. We used pure coconut sugar, sour *makhuea priao* instead of cherry tomatoes, and no peanuts or MSG. I remembered it as intense; it was rich but paler, the *pla ra* gentle. Each difference was a choice.

If the same regional dish is looked up in a government list, on a recipe website and in a home kitchen, will the three records agree? Thailand keeps all three. The Department of Cultural Promotion (DCP) asks every province to nominate local dishes for its "Thailand Best Local Food: The Lost Taste" programme; recipe portals publish thousands of recipes; and home cooks make what season, cost and habit allow. Each record answers to a different pressure, yet each is called "Thai regional food". This paper reports the first comparison, state against web; interviews with home cooks in Nakhon Ratchasima and Buri Ram (November–December 2026) will complete the triangle.

## 2. Background and gap

Thai food studies have long shown that "Thai cuisine" is curated. Van Esterik (2008; 2018) describes a standardised national cuisine built on royal and central styles, which absorbed northern and northeastern specialties while bypassing much regional diversity. State programmes such as Global Thai then packaged that cuisine for export (Sunanta 2005). Heritage studies call such state curation an "authorised" discourse (Smith 2006), and dataset studies show that every corpus carries its assembler's choices (Gebru et al. 2021). Computational gastronomy models recipes as ingredient sets (Ahn et al. 2011), and DH projects model historical recipe collections (Artese and Gagliardi 2024); however, neither often asks who produced the corpus.

This leaves three gaps. First, I know of no study that compares state, commercial and home records of the same cuisine for the same places. Second, none checks whether ingredient lists still describe a dish that can be cooked. Third, standard distinctiveness measures, log-odds (Monroe, Colaresi and Quinn 2008) and Zeta (Burrows 2007), count only what a corpus contains, so a region's refusals, the ingredients it would never use, stay invisible. FlavorMap addresses all three; this paper reports the first.

## 3. Data: three registers

I treat each source as a register: a record of one cuisine shaped by a particular selection pressure (Table 1). None is ground truth; the comparison between them is the instrument.

The official register is the DCP programme (food.culture.go.th, programme year 2568). Provincial cultural councils nominate dishes, and a central committee selects them, deliberately favouring traditional dishes at risk of being forgotten over famous ones (Bangkok Post 2023). From 231 submission forms, three per province, I loaded 203 recipes from 74 provinces (the rest lacked a readable province or were image-only scans); 144 have between 3 and 25 mapped ingredients and enter the analysis. The commercial register is two Thai recipe portals, Kapook (1,360 recipes) and MThai (193). Only 86 web recipes carry a region claim in their metadata or hand-confirmed text; 83 enter the analysis. The domestic register is twelve planned home-cook interviews.

Informants' names and contact details are removed before any database write, and a test enforces this. Only ingredient lists are stored, site terms are audited, and interviews use a Thai-language consent form with a parent present.

**Table 1. Three registers (counts at submission).**

| Register | Source | Recipes analysed | Selection pressure |
|---|---|---|---|
| Official | DCP local-food forms, 2568 | 144 (of 203 loaded; 74 provinces) | Cultural policy; preservation of endangered dishes; three per province |
| Commercial | Kapook, MThai | 83 region-labelled (of 1,553) | Web publishing, readership, ingredient availability |
| Domestic | Interviews, Nakhon Ratchasima and Buri Ram | 0 (12 planned) | Season, cost, habit, what grows nearby |

## 4. Method

Ingredients are normalised in Thai, not through English glosses, to a controlled vocabulary of 492 entries. It was built from 5,864 logged mapping decisions and covers 81.4% of ingredient mentions in the two registers analysed.

Because web recipes rarely name a province, the unit of analysis is the region. For each region and register, I build an ingredient vector weighted by TF-IDF, which favours distinctive over merely common ingredients. I then measure the cosine distance between the official and commercial vectors, where 0 means identical ingredient profiles and 1 means no shared ingredients. To test whether a distance is larger than chance, I pool each region's recipes, reassign the official and commercial labels 9,999 times, report the share of shuffles at least as distant, and adjust across the four regions with Holm's method (Holm 1979). A region-label shuffle, planned first, is reported as a secondary test. Each distance carries a 95% bias-corrected bootstrap interval (9,999 resamples). Robustness checks repeat the analysis with prevalence weighting and for each site separately. These analyses preceded pre-registration and are therefore exploratory.

## 5. Preliminary results

Three findings stand out. First, the web barely records regional origin: only 86 of 1,553 recipes claim a region. This matters because, on these portals, someone looking up a regional dish will mostly find recipes that never say where the dish comes from. Second, where it does, state and web records differ beyond chance in all four regions (Holm-adjusted p = 0.0004–0.0198; Table 2). Third, the gap is general rather than regional: under the secondary test, no region's gap exceeds the others' (0 of 4).

**Table 2. Official–commercial cosine distance (TF-IDF, pooled sites).**

| Region | n official / web | Distance | 95% CI | p (register shuffle, Holm) |
|---|---|---|---|---|
| Northeast | 34 / 35 | 0.430 | 0.286–0.485 | 0.0004 |
| South | 28 / 18 | 0.494 | 0.393–0.483* | 0.0108 |
| Central | 49 / 18 | 0.568 | 0.453–0.592 | 0.0021 |
| North | 33 / 12 | 0.649 | 0.541–0.649* | 0.0198 |

*Observed distance lies just outside its bias-corrected interval; small resampled groups bias cosine distance upward.

However, I do not read this ranking as regional disagreement. The region with the most web recipes (35) is closest and the one with the fewest (12) is farthest. This means that the North's distance may partly reflect its small sample, since small samples inflate cosine distance. Central's result also rests on a single collection: 13 of its 18 web recipes come from one portal's Chai Nat tag, and without them the difference is no longer significant (p = 0.193, n = 5). Neither portal alone differs from the state record in all four regions, so the pooled result needs both sites. In the Northeast, both records share shallots and culantro; web recipes add ground chilli, fish sauce and toasted rice powder, state recipes lemongrass and salt (Figure 1).

## 6. Creativity under constraint

Recipes are creativity under constraint: the state selects to preserve, portals to attract readers, and home cooks to fit season and budget. However, data pipelines flatten all three into ingredient lists, so FlavorMap uses cooking itself as a research method. In eight planned cook-alongs, I cook from the normalised lists alone and record what each list loses, such as quantities, order and technique. This tests the dataset against the practice it claims to describe. The interviews also treat refusal as authorship. Question 9 asks: "What do people from other provinces put in this dish that our home would never put in?" (อะไรที่คนจังหวัดอื่นใส่ในจานนี้ แต่บ้านเราไม่มีวันใส่?). The answers will give each region a list of absences, like the peanuts and MSG my grandmother leaves out (§1), that ingredient counts cannot see. This will test whether regional identity lies in what cooks refuse as much as in what they use.

## 7. Limitations and next steps

Three official dishes per province make intervals wide, and web regional labels are scarce and come from two portals. Because each register selects its own dishes, and the state deliberately selects endangered ones, distance reflects which dishes are recorded as well as how; separating the two is a task for the full paper. Next come the interviews (December 2026), an open lexicon release (January 2027) and the full paper (March 2027).

## AI-use disclosure

Claude Code (Anthropic) helped build the data pipeline and Thai text extraction and drafted lexicon entries, which I reviewed. Claude drafted this text from my outline, decisions and results, condensed my cooking notes for §1, suggested the Thai food-studies sources, and revised the wording to match my own writing style, using my earlier lab reports as samples. I revised the text, checked every number against the results files, and made every analytical decision; each is logged with its reasoning in docs/decisions.md.

## Appendix

Figure 1. TF-IDF weights of the 25 most variable ingredients. Columns pair official (O) and web (W) records per region, n below; darker means more distinctive.

## References

Ahn, Y.-Y., Ahnert, S. E., Bagrow, J. P., and Barabási, A.-L. (2011). Flavor network and the principles of food pairing. *Scientific Reports* 1, 196.

Artese, M. T., and Gagliardi, I. (2024). A comparative analysis of historical culinary recipes using topic modeling and data visualization. *Digital Presentation and Preservation of Cultural and Scientific Heritage* 14. https://doi.org/10.55630/dipp.2024.14.15

Bangkok Post (2023). Govt official defends local food project. https://www.bangkokpost.com/thailand/general/2644878/govt-official-defends-local-food-project (accessed 21 November 2026).

Burrows, J. (2007). All the way through: testing for authorship in different frequency strata. *Literary and Linguistic Computing* 22(1), 27–47.

Department of Cultural Promotion (2025). [Thailand Best Local Food: The Lost Taste — provincial local-food submission forms, programme year 2568]. https://food.culture.go.th (accessed 16 August 2026).

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., and Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM* 64(12), 86–92.

Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics* 6(2), 65–70.

Monroe, B. L., Colaresi, M. P., and Quinn, K. M. (2008). Fightin' words: lexical feature selection and evaluation for identifying the content of political conflict. *Political Analysis* 16(4), 372–403.

Smith, L. (2006). *Uses of Heritage*. London: Routledge.

Sunanta, S. (2005). The globalization of Thai cuisine. Paper presented at the Canadian Council for Southeast Asian Studies Conference, York University, Toronto, 14–16 October.

Van Esterik, P. (2008). *Food Culture in Southeast Asia*. Westport, CT: Greenwood Press.

Van Esterik, P. (2018). Culinary colonialism and Thai cuisine: the taste of crypto-colonial power. *Dublin Gastronomy Symposium 2018 – Food and Power*. Dublin: Technological University Dublin.
