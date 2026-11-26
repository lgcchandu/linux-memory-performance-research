#include <chrono>
#include <iostream>
#include <vector>
#include <cstdint>
#include <string>
int main(int argc,char**argv){
 if(argc!=2)return 1; size_t n=std::stoull(argv[1])*1024/sizeof(uint64_t); if(n<1 || n>(1ULL<<27))return 2;
 std::vector<uint64_t> a(n,1); uint64_t sum=0; size_t repeats=std::max(size_t(2),size_t(16000000)/n);
 auto start=std::chrono::steady_clock::now();
 for(size_t r=0;r<repeats;r++){ for(size_t i=0;i<n;i++) sum+=a[i]; asm volatile("" : "+r"(sum) : : "memory"); }
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
 std::cout<<double(n)*8*repeats/sec/1e9<<","<<sum<<"\n";
}
