from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsDftkit(CMakePackage):
    """TRIQS: DFT converters (and the Wien2k dmftproj program) for DFT+DMFT calculations"""

    homepage = "https://triqs.github.io/dftkit"
    url      = "https://github.com/TRIQS/dftkit/releases/download/4.0.1/dftkit-4.0.1.tar.gz"

    version('4.0.1', sha256='2b558f78a5a71fab80b6c47142c9eac25a3a6232c215dadd61bd708f99dbc57c')
    version('4.0.0', sha256='97b01d61af8132dde0e280ae4a872eec29908d7eb4b03fb649f848af83ae6bf7')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    depends_on('triqs@4.0', type=('build', 'link'))
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    extends('python')
