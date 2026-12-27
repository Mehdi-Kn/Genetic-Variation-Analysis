# Genetic Variation Analysis Using VCF and FASTA

## Breast cancer genetics · Do discovery signals replicate?

Among four selected variants, two had a stage II 95% interval entirely above an odds ratio of one. For rs4784227, the per-allele odds ratio was 1.19 in discovery and 1.30 in replication.

[Study walkthrough and reproduction instructions](medical/README.md) · [Data](medical/data/) · [Results](medical/results/tables/)

![Which signals persist in independent data?](medical/results/figures/forest.png)

---

## Additional teaching material

## What changes when larger groups receive more weight?

This example uses published summary measurements for 181 Aleppo pine seedlings in 20 post-fire groups. Each point represents a group. Observed heterozygosity (Ho) measures how frequently different alleles were observed together. Expected heterozygosity (He) is derived from allele frequencies.

![What changes when larger groups receive more weight?](results/figures/heterozygosity.png)

**Read the figure.** Thirteen groups have Ho above He. The equal-group averages are 0.4330 and 0.4093. Weighting the displayed group estimates by sample size gives 0.433630 and 0.410906. Neither average reconstructs the pooled estimator from individual genotypes. A departure from equality does not establish selection.

**Try it.** Find group 28 and compare its size with group 20. Which gets more weight under each rule? Why is 42b kept separate from 42?

Run the example with base R 4.5 from the repository root. No network access is required.

```bash
Rscript --vanilla src/example.R
Rscript --vanilla tests/example.R
```

[Example data](data/example/) · [Result table](results/tables/heterozygosity.tsv) · [Code](src/example.R) · [Checks](tests/example.R)

The automated checks cover this example only. The original workflow below has separate dependencies and has not been run end to end.

## Project Overview

This project aims to analyze single nucleotide polymorphisms (SNPs) from a VCF (Variant Call Format) file to identify associations with specific traits or diseases. The analysis involves reading the VCF file, performing a basic association test using a phenotype file, and visualizing significant SNPs. This project is essential for understanding the genetic basis of diseases and can contribute to personalized medicine approaches.

## Features

- **VCF File Handling:** Efficiently loads and processes genetic data from VCF files.
- **Genotype to Phenotype Association:** Performs association tests between SNP genotypes and phenotypes (e.g., disease presence).
- **Multiple Testing Correction:** Applies Bonferroni correction to control for false positives.
- **Data Visualization:** Generates plots to visualize significant SNPs.

## Requirements

- **R Version:** 4.0 or higher
- **R Packages:**
  - `VariantAnnotation` (for reading and handling VCF files)
  - `GenomicRanges` (for working with genomic data)
  - `ggplot2` (for plotting)
  - `dplyr` (for data manipulation)

## Installation

To set up this project locally, follow these steps:

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Mehdi-Kn/Genetic-Variation-Analysis.git
   ```

2. **Navigate to the project directory:**

   ```bash
   cd Genetic-Variation-Analysis
   ```

3. The base R example above is self-contained. The original [src/CODE.R](src/CODE.R) uses additional packages and external inputs.

## Data Preparation

The bundled data consist of published group summaries. Individual VCF and phenotype files are not distributed with this repository.

## Usage

Use the two commands above to recreate the worked example. The original script is a separate template whose association analysis has not been run here.

## Example Files

See [data/example](data/example) for the input and its source record.

## Results

The result table describes groups of seedlings. No individual-level association tests were performed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue if you have any suggestions or find any bugs.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- This project utilizes the `VariantAnnotation` package for VCF handling, which is part of the Bioconductor project.
- Special thanks to the R and bioinformatics communities for their ongoing support and development of essential tools.
