# Genetic Variation Analysis Using VCF and FASTA

## Worked examples

| Example | Starting data | Results |
|---|---|---|
| [Breast cancer genetics](examples/breast-cancer-genetics/README.md) | Published odds ratios for four variants | [Figure guide](examples/breast-cancer-genetics/results/README.md) · [Tables](examples/breast-cancer-genetics/results/tables/) |
| [Aleppo pine diversity](examples/aleppo-pine/README.md) | Published summaries for 181 seedlings | [Plot](examples/aleppo-pine/results/figures/heterozygosity.png) · [Table](examples/aleppo-pine/results/tables/heterozygosity.tsv) |

[Browse both examples](examples/) · [Medical genomics course](https://mehdi-kn.github.io/genomicslab/website/medical.html)

The automated checks cover both examples. The original workflow below has separate requirements and has not been validated end to end here.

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

See the [pine study](examples/aleppo-pine/README.md) for the base R commands. The original script is a separate template whose association analysis has not been run here.

## Example Files

See [pine study data](examples/aleppo-pine/data/) for the input and its source record.

## Results

The result table describes groups of seedlings. No individual-level association tests were performed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue if you have any suggestions or find any bugs.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- This project utilizes the `VariantAnnotation` package for VCF handling, which is part of the Bioconductor project.
- Special thanks to the R and bioinformatics communities for their ongoing support and development of essential tools.
