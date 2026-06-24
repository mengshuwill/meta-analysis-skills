# 检索

Use this file to design and document a systematic search strategy for imaging AI diagnostic accuracy or prediction model systematic reviews.

## Database coverage

Minimum required for a systematic review:

| Database | Required? | Notes |
|---|---|---|
| PubMed / MEDLINE | Required | Core biomedical database |
| EMBASE | Required | Covers European and pharmacological literature |
| Cochrane Library | Required for DTA | CENTRAL, CDSR, DARE, HTA |
| Web of Science | Recommended | Conference proceedings, broader coverage |
| Scopus | Optional | Broad coverage, good for AI/CS literature |
| IEEE Xplore | Recommended for AI | Engineering and CS conference papers |
| arXiv | Recommended for AI | Preprints, latest AI methods |
| Google Scholar | Optional (supplementary) | Hard to reproduce, use for grey literature |

Grey literature sources:

| Source | Use for |
|---|---|
| ClinicalTrials.gov | Registered trials, unpublished results |
| WHO ICTRP | International trial registry |
| PROSPERO | Registered SR protocols (avoid duplication) |
| OpenGrey / GreyNet | Grey literature databases |
| Conference proceedings | RSNA, ECR, MICCAI, RSNA, ISMRM |
| Preprint servers | medRxiv, arXiv, Research Square |

## Search structure

Build the search as three concept blocks combined with AND:

```text
Concept 1: Imaging modality and AI
(artificial intelligence OR deep learning OR machine learning OR
 convolutional neural network OR transformer OR radiomics OR
 computer-aided detection OR foundation model)

Concept 2: Target condition
[condition-specific terms, MeSH/Emtree where available]

Concept 3: Diagnostic accuracy / prediction
(diagnostic accuracy OR sensitivity OR specificity OR
 ROC OR AUC OR predictive model OR prognostic model OR
 validation)
```

## Diagnostic accuracy search filters

Use validated search filters when available:

| Filter | Source | Use for |
|---|---|---|
| Haynes broad filter (2004) | PubMed Clinical Queries | High-sensitivity diagnostic accuracy search |
| Haynes narrow filter (2004) | PubMed Clinical Queries | High-specificity diagnostic accuracy search |
| EMBASE diagnostic accuracy filter | Cochrane DTA Group | EMBASE-specific DTA filter |
| PRESS 2015 checklist | PMID 27005575 | Peer review of electronic search strategies |

## Search documentation (PRISMA-S)

For each database, document:

```text
Database: [name]
Platform: [e.g., Ovid, PubMed, embase.com]
Search date:
Date range searched:
Language restrictions:
Search strategy (copy-pasteable):
  [full search string with line numbers]
Records retrieved:
```

## PRESS peer review

Have the search strategy peer-reviewed using PRESS 2015 checklist:

| PRESS element | Check |
|---|---|
| Translation of research question to search concepts | |
| Boolean and proximity operators | |
| Subject headings (MeSH/Emtree) | |
| Text word searching (free-text) | |
| Spelling, syntax, and line numbers | |
| Limits and filters | |
| Overall assessment | |

## Search update before submission

- If search date > 6 months old at submission: update the search
- Document date of last search in the manuscript
- Add new studies found to PRISMA flow diagram

## Output

```text
Search Strategy
- Review question:
- Search date:
- Date range:

Database coverage
| Database | Platform | Records | Search date |

PubMed search strategy
[copy-pasteable full strategy]

EMBASE search strategy
[copy-pasteable full strategy]

Grey literature sources
| Source | Records |

PRESS assessment
- Reviewer:
- Assessment: [approved with minor changes / approved with major changes]
- Changes made:

Search limitations
- Language restrictions:
- Date restrictions:
- Databases not searched (with reason):

Author input needed
- [confirm search date, platform access, librarian involvement]
```
