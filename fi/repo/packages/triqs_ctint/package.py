from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsCtint(CMakePackage):
    """TRIQS: continuous-time interaction-expansion impurity solver"""

    homepage = "https://triqs.github.io/ctint"
    url      = "https://github.com/TRIQS/ctint/releases/download/4.0.2/ctint-4.0.2.tar.gz"

    version('4.0.2', sha256='182ea83fc317b0210b787f37f7d535c1f9c63722cba978a8cab8259b1eddb300')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    depends_on('fftw@3: precision=float,double', type=('build', 'link'))
    depends_on('triqs@4.0', type=('build', 'link'))
    depends_on('triqs-hartree-fock@4.0', type=('build', 'run'))
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    extends('python')

    def cmake_args(self):
        args = super().cmake_args()
        # use the installed triqs-hartree-fock instead of cloning and bundling it
        args.append('-DBuild_Deps=Never')

        return args
