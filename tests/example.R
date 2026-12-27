source("src/example.R")
d <- read.delim("data/example/input.tsv")
x <- calculate(d)
stopifnot(file.size("results/figures/heterozygosity.png") > 5000)
g <- d[d$group!="Total",]
stopifnot(sum(g$n)==181, nrow(g)==20, sum(g$observed>g$expected)==13,
          x$Ho[1]==0.433, x$He[1]==0.4093)
stopifnot(inherits(try(calculate(rbind(d,d[1,])), silent=TRUE), "try-error"))
message("Counts and duplicate rejection passed")
