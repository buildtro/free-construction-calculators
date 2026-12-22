# Free Construction Calculators by BuildTro

BuildTro is a collection of free online calculators and practical planning resources for construction, renovation, landscaping, and building-material estimates.

**Live calculators:** [https://buildtro.com](https://buildtro.com)

> **Repository scope:** This repository contains formula references and documentation for the calculators listed on BuildTro. The interactive calculator applications and their website source code are hosted separately on BuildTro.com; they are not included in this repository.

Calculations are planning estimates. Confirm dimensions, product yields, local requirements, and prices with the relevant supplier or qualified professional before ordering materials or making project decisions.

## Browse calculators

The live site groups its calculators into these categories:

| Category | Calculator count | Browse |
|---|---:|---|
| Concrete | 9 | [Concrete calculators](https://buildtro.com/category-concrete.html) |
| Dumpster | 11 | [Dumpster calculators](https://buildtro.com/category-dumpster.html) |
| Fencing | 4 | [Fencing calculators](https://buildtro.com/category-fencing.html) |
| Finishes | 10 | [Finishes calculators](https://buildtro.com/category-finishes.html) |
| Flooring | 9 | [Flooring calculators](https://buildtro.com/category-flooring.html) |
| Landscaping | 10 | [Landscaping calculators](https://buildtro.com/category-landscaping.html) |
| Layout | 10 | [Layout calculators](https://buildtro.com/category-layout.html) |
| Materials | 21 | [Materials calculators](https://buildtro.com/category-materials.html) |
| Project budgets | 10 | [Project budget calculators](https://buildtro.com/category-project-budgets.html) |
| Roofing | 6 | [Roofing calculators](https://buildtro.com/category-roofing.html) |
| **Total** | **100** | [All calculators](https://buildtro.com) |

## Popular calculators

- **Concrete:** [Slab volume](https://buildtro.com/concrete-slab-volume.html), [slab cost](https://buildtro.com/concrete-slab-cost.html), [concrete bags](https://buildtro.com/concrete-bags.html), and [footing volume](https://buildtro.com/concrete-footing-volume.html).
- **Waste and fencing:** [Dumpster rental cost](https://buildtro.com/dumpster-rental-cost.html), [dumpster weight](https://buildtro.com/dumpster-weight.html), [fence cost](https://buildtro.com/fence-cost.html), and [fence pickets](https://buildtro.com/fence-pickets.html).
- **Roofing and landscaping:** [Roofing squares](https://buildtro.com/roofing-squares.html), [roof replacement cost](https://buildtro.com/roof-replacement-cost.html), [gravel](https://buildtro.com/gravel-calculator.html), [mulch volume](https://buildtro.com/mulch-volume.html), and [topsoil volume](https://buildtro.com/topsoil-volume.html).
- **Finishes and budgets:** [Paint](https://buildtro.com/paint-calculator.html), [tile](https://buildtro.com/tile-calculator.html), [kitchen remodel budget](https://buildtro.com/kitchen-remodel-budget.html), and [bathroom remodel budget](https://buildtro.com/bathroom-remodel-budget.html).

## Formula documentation

The `docs/formulas/` directory collects planning formulas, unit relationships, and practical assumptions by category.

| Documentation | Covers |
|---|---|
| [Concrete](docs/formulas/concrete.md) | Slabs, driveways, footings, concrete bags, and material cost |
| [Dumpster](docs/formulas/dumpster.md) | Debris volume, weight, tonnage, and rental estimates |
| [Fencing](docs/formulas/fencing.md) | Posts, panels, pickets, rails, and staining |
| [Finishes](docs/formulas/finishes.md) | Paint, coatings, sealers, and stains |
| [Flooring](docs/formulas/flooring.md) | Floor area, waste allowance, boxes, and installation estimates |
| [Landscaping](docs/formulas/landscaping.md) | Mulch, soil, sand, gravel, trenches, and bulk-material weight |
| [Layout](docs/formulas/layout.md) | Studs, joists, furring strips, battens, slats, and blocking |
| [Materials](docs/formulas/materials.md) | Sheet goods, masonry, pavers, rolls, and coverage products |
| [Project budgets](docs/formulas/project-budgets.md) | Line items, estimates, and contingency |
| [Roofing](docs/formulas/roofing.md) | Roof pitch, area, squares, shingle bundles, and cost |

See the [documentation index](docs/README.md) for guidance on units, assumptions, and using these references.

## Common calculation principles

- **Keep units consistent.** Convert all dimensions to the same unit before applying a geometric formula.
- **Use the right geometry.** For example, rectangular volume is length × width × depth; irregular shapes may need to be split into simpler sections.
- **Separate calculated quantity from order quantity.** Add a waste or contingency allowance only when appropriate, and make the allowance visible.
- **Use product-specific data.** Bag yield, material density, coverage rate, panel size, and pack quantity vary; prefer current manufacturer or supplier specifications.
- **Round purchase quantities appropriately.** Whole bags, boxes, panels, and similar products generally need to be rounded up, not rounded to the nearest integer.

## Contributing

Corrections and well-supported improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

For a formula correction, include the calculator or category, the current and proposed formulas, clearly defined units, a numerical test case, the expected result, and a reliable source or product specification where relevant.

## Guides and resources

- [Articles and planning resources](https://buildtro.com/articles.html)
- [Planning guides](https://buildtro.com/guides.html)
- [Suppliers and contractors](https://buildtro.com/suppliers.html)
- [Editorial policy](https://buildtro.com/editorial-policy.html)
- [Disclaimer](https://buildtro.com/disclaimer.html)

## License and disclaimer

The files in this repository are provided under the [MIT License](LICENSE). This license applies to material in this repository; it does not by itself grant rights to third-party materials or separate assets on the BuildTro website.

The formulas and outputs are for general planning and estimation. They are not engineering design, structural advice, a supplier quote, or a substitute for local code requirements. Actual quantities and costs can vary with site conditions, installation methods, product specifications, and location.
