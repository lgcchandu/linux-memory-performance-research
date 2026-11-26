#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
#include <string>
int main(int argc,char**argv){
 if(argc!=4){std::cerr<<"usage: memory SIZE_KIB MODE SEED\n";return 1;}
 size_t n=std::stoull(argv[1])*1024/sizeof(uint32_t); std::string mode=argv[2];
 if(n<2 || n> (1ULL<<28) || (mode!="sequential" && mode!="random")) return 2;
 std::vector<uint32_t> next(n), order(n); std::iota(order.begin(),order.end(),0);
 std::mt19937 rng(std::stoul(argv[3])); if(mode=="random") std::shuffle(order.begin(),order.end(),rng);
 for(size_t i=0;i<n;i++) next[order[i]]=order[(i+1)%n];
 std::vector<uint32_t>().swap(order);
 uint32_t p=0; for(size_t i=0;i<n;i++) p=next[p];
 size_t steps=std::max(n*2,size_t(4000000));
 auto start=std::chrono::steady_clock::now();
 for(size_t i=0;i<steps;i++) p=next[p];
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
 std::cout<<sec*1e9/steps<<","<<steps<<","<<p<<"\n";
}
