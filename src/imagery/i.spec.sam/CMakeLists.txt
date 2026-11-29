cmake_minimum_required(VERSION 3.22)

project(i.spec.sam)

include(build_addon)

find_M()
find_OpenMP()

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
  local_proto.h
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
  OPTIONAL_DEPENDS
    OpenMP::OpenMP_C
  DOCFILES
    ${PROJECT_NAME}.html
    ${PROJECT_NAME}.md)
