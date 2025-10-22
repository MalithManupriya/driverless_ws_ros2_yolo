# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_midline_estimator_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED midline_estimator_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(midline_estimator_FOUND FALSE)
  elseif(NOT midline_estimator_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(midline_estimator_FOUND FALSE)
  endif()
  return()
endif()
set(_midline_estimator_CONFIG_INCLUDED TRUE)

# output package information
if(NOT midline_estimator_FIND_QUIETLY)
  message(STATUS "Found midline_estimator: 0.0.1 (${midline_estimator_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'midline_estimator' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT midline_estimator_DEPRECATED_QUIET)
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(midline_estimator_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${midline_estimator_DIR}/${_extra}")
endforeach()
