MODULE_TOPDIR = ../..

PGM = i.spec.sam

LIBES        = $(GISLIB) $(GMATHLIB) $(LALIB) $(IMAGERYLIB) $(RASTERLIB)
DEPENDENCIES = $(GISDEP) $(GMATHDEP) $(LADEP) $(IMAGERYDEP) $(RASTERDEP)

EXTRA_CFLAGS = -fopenmp
EXTRA_LIBS   = -lgomp

include $(MODULE_TOPDIR)/include/Make/Module.make

default: cmd
