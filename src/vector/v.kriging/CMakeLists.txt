cmake_minimum_required(VERSION 3.22)

project(v.kriging)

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
  geostat.c
  getval.c
  local_proto.h
  main.c
  quantile.c
  spatial_index.c
  stat.c
  utils_kriging.c
  utils_raster.c
  utils_write.c
  utils.c)

build_addon(
  ${PROJECT_NAME}
  GRASSLIBS
    dbmibase
    dbmiclient
    gis
    gmath
    ${grass_la}
    raster
    raster3d
    rtree
    vector
  SOURCES ${sources}
  DEPENDS
    LIBM
  DOCFILES
    v.kriging.html
    v.kriging.md)
