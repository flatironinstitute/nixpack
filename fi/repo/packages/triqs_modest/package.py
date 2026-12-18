from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsModest(CMakePackage):
    """TRIQS: Modular Electronic Structure Toolkit"""

    homepage = "https://triqs.github.io/modest"
    url      = "https://github.com/TRIQS/modest/releases/download/4.0.1/modest-4.0.1.tar.gz"

    version('4.0.1', sha256='9854e00b946ab8cf9a900bb13a8d99cab083168a183abf37f518c833dfe49b0c')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    depends_on('triqs@4.0', type=('build', 'link'))
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    extends('python')
