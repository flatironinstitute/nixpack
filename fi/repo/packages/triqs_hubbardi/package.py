from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsHubbardi(CMakePackage):
    """TRIQS: Hubbard I solver"""

    homepage = "https://triqs.github.io/hubbardI"
    url      = "https://github.com/TRIQS/hubbardI/releases/download/4.0.0/hubbardI-4.0.0.tar.gz"

    version('4.0.0', sha256='57b0a4c36560148797e65c3ff09d6988d73cdc09f597abd60490ba7ae276e519')
    version('3.3.0', sha256='374fb0d7c5a52f9bda3763cb6910a9bdeb8f2e3d1494dfe1024f3e0be098edf6')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    for v in ('3.3', '4.0'):
        depends_on(f'triqs@{v}', type=('build', 'link'), when=f'@{v}')
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    extends('python')
