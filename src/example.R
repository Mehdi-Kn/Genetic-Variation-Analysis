# Run from the project root with Rscript --vanilla.
calculate <- function(d) {
    stopifnot(nrow(d) > 0L, !anyNA(d$group))
    stopifnot(!anyDuplicated(d$group),sum(d$group=="Total")==1)
    g <- d[d$group!="Total",]
    stopifnot(!anyNA(g),all(g$n>0),all(g$observed>=0 & g$observed<=1),all(g$expected>=0 & g$expected<=1))
    data.frame(weight=c("equal","sample_size"),
               Ho=round(c(mean(g$observed),weighted.mean(g$observed,g$n)),6),
               He=round(c(mean(g$expected),weighted.mean(g$expected,g$n)),6))
}

main <- function() {
    d <- read.delim("data/example/input.tsv", stringsAsFactors = FALSE)
    out <- calculate(d)
    for (folder in c("results/tables", "results/figures"))
        dir.create(folder, recursive = TRUE, showWarnings = FALSE)
    write.table(out, "results/tables/heterozygosity.tsv", sep = "\t", quote = FALSE, row.names = FALSE)
    png("results/figures/heterozygosity.png", width = 1650, height = 990, res = 165)
    on.exit(dev.off())
    par(mar = c(4, 5, 4, 2), las = 1, fg = "#153c50", col.main = "#153c50")
    cols <- c("#116b69", "#a64b26")

    g <- d[d$group!="Total",]
    plot(g$expected,g$observed,pch=19,col=cols[1],cex=1.3,xlim=c(.2,.6),ylim=c(.2,.6),
         xlab="Expected heterozygosity",ylab="",main="Observed versus expected heterozygosity")
    abline(0,1,lty=2,col="#657989")
    mtext("Observed",2,3,las=0)
    legend("bottomright",legend=c("Seedling group","Equal values"),col=c(cols[1],"#657989"),
           pch=c(19,NA),lty=c(NA,2),bty="n")
    mtext("Gershberg et al. (2016), Table 1",3,.35,cex=.8)
}

if (sys.nframe() == 0L) main()
