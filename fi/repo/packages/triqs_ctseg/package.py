from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsCtseg(CMakePackage):
    """A segment picture impurity solver with spin-spin interactions. """

    homepage = "https://triqs.github.io/ctseg"
    url      = "https://github.com/TRIQS/ctseg/releases/download/4.0.1/ctseg-4.0.1.tar.gz"

    version('4.0.1', sha256='008e0af750faeba0427ad0d7e0079186c7afa02db6738762a2198080a486397d')
    version('4.0.0', sha256='a0125d969544f5844c13b42ef8606dec0d5a1c2b99e7c588c2597b8d390eb19c')
    version('3.3.0', sha256='2fc8c358e339b22d40c7d8b8b60f2a6f61bce786045f3fe0831b86447e2e9c8f')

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
