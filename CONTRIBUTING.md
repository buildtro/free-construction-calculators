# Contributing

Thanks for helping improve the construction-calculation references in this repository.

This repository currently contains formula documentation and links to the live BuildTro calculators. It does not contain the source code for the interactive calculators.

## Before you open an issue or pull request

For a proposed formula correction or documentation change, provide enough information for another person to reproduce and review it.

Please include:

1. **Calculator or category:** Identify the relevant BuildTro calculator or formula document.
2. **Current and proposed formula:** Show the expression you believe should change and the replacement.
3. **Variable definitions and units:** Define every variable and state its unit.
4. **Numerical test case:** Provide sample inputs, the expected result, and the steps used to calculate it.
5. **Supporting reference:** Link to a suitable standard, manufacturer specification, supplier data sheet, or other reliable source when the claim depends on a product or material property.
6. **Assumptions and limits:** Explain relevant geometry, site conditions, waste factors, density, yield, coverage, or rounding assumptions.

## Formula review checklist

Before submitting a change, check that:

- All dimensions use consistent units before the formula is applied.
- Unit conversions are explicit and mathematically correct.
- The formula matches the geometry or estimation method being described.
- Purchase quantities are rounded in the correct direction where whole units are required.
- Waste factors and contingency percentages are presented as assumptions, not universal requirements.
- Product-dependent values (such as bag yield, density, and coverage) are identified as variable and should be checked against current product data.
- The example can be independently recalculated.
- Limitations and safety disclaimers remain clear.

## Scope

- Keep changes focused on construction, renovation, materials, layout, landscaping, and project-estimation formulas.
- Do not present planning estimates as structural engineering advice or code-compliance determinations.
- Do not invent manufacturer specifications, local prices, standards, or test results.
- Keep external links relevant to the formula or reader task. Do not add keyword-stuffed or unrelated promotional links.
- Do not include personal, confidential, or customer data in issues or examples.

## Pull request checklist

- [ ] I identified the affected formula document or calculator category.
- [ ] I defined the variables and units.
- [ ] I included a reproducible numerical example.
- [ ] I added a reliable source where product- or standard-specific data is involved.
- [ ] I reviewed assumptions, rounding, and limitations.
- [ ] I checked the documentation links I changed.
