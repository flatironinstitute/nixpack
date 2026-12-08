from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

class TriqsMaxent(CMakePackage):
    """TRIQS: modular Maximum Entropy program to perform analytic continuation."""

    homepage = "https://triqs.github.io/maxent"
    url      = "https://github.com/TRIQS/maxent/releases/download/4.0.1/maxent-4.0.1.tar.gz"

    version('4.0.1', sha256='178c857a49ac379184cad42724109b816234757ee4829db65538b95a050649ed')
    version('4.0.0', sha256='4d116bb74ed17fa0c63ea9522e85db172f38c308b503b26ebe1c8882c9c139c3')
    version('3.3.0', sha256='e28507093a9a51466d64a83ccc2686b35b78091fe44616d4d1f66a54fbd841c1')
    version('1.2.0', sha256='41be8c4233df47c7c4454bce9b611d0dc8fb117778a5c4f7352ebf6bd7b9ac77')
    version('1.1.1', sha256='b0e00bcd5e8b143faf23d47225c53b8ceec36537ce4a97fe725874e7e9214289')
    version('1.1.0', sha256='87523adabdfe0c6d0a1fd84bdc1b4bceed64361adde922809d85e19c155e4c68')
    version('1.0.0', sha256='798383792902b5085ec3da01ddd2866fa337037bfdffe1df42475624fe0cb1a8')

    # TRIQS Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on('cmake', type='build')
    depends_on('mpi', type=('build', 'link'))
    for v, t in (('1.0', '3.0'), ('1.1', '3.1'), ('1.2', '3.2'), ('3.3', '3.3'), ('4.0', '4.0')):
        depends_on(f'triqs@{t}', type=('build', 'link'), when=f'@{v}')
    depends_on('python@3.7:', type=('build', 'link', 'run'))
    extends('python')
