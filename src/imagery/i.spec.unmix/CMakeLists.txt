cmake_minimum_required(VERSION 3.22)

project(i.spec.unmix)

include(build_addon)

find_M()

# The G_matrix_*, G_vector_*, and G_matvect_* functions (la.h) are in the
# la library if GRASS has one, otherwise in gmath. Requesting a component
# that GRASS did not install is an error.
find_package(GRASS REQUIRED)
if(EXISTS "${GRASS_DIR}/GRASS_laTargets.cmake")
  set(grass_la la)
endif()

set(sources
  global.h
  hist.c
  histogram.c
  main.c
  open.c
  spec_angle.c)

build_addon(
  ${PROJECT_NAME}
  SOURCES ${sources}
  GRASSLIBS
    gis
    gmath
    ${grass_la}
    imagery
    raster
  DEPENDS LIBM
  DOCFILES
    mixed_pixels_spectrum.png
    ${PROJECT_NAME}.html
    ${PROJECT_NAME}.md)
