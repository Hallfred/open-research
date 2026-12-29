#include <algorithm>
#include <array>
#include <bit>
// Signed moments from arbitrary periods (k,h), including odd heights.
#include <string>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Word=unsigned __int128;
using Table=std::vector<Word>;
using Digits=std::array<uint64_t,8>;
constexpr Word base=Word(1)<<54;

// Most significant limb first, base 2^32.
Digits product(Word a,Word b) {
  Digits p{};
  for(int i=0;i<4;++i){
    uint64_t carry=0;
    for(int j=0;j<4;++j){
      uint64_t x=uint64_t(uint32_t(a>>(32*i)))*uint32_t(b>>(32*j))+carry+p[7-i-j];
      carry=x>>32;
      p[7-i-j]=uint32_t(x);
    }
    p[3-i]=carry;
  }
  return p;
}
std::string dec(Word x) {
  std::string s;
  do { s.push_back('0'+x%10); x/=10; } while(x);
  std::reverse(s.begin(),s.end());
  return s;
}
struct Sum {
  Digits a{};
  void add(Word x,Word y) {
    auto t=product(x,y);
    for(int j=0;j<8;++j) a[j]+=t[j];
  }
  void print() {for(auto x:a) std::cout << " " << x;}
};
int bits(Word x) {
  auto top=uint64_t(x>>64);
  return top ? 128-std::countl_zero(top) : 64-std::countl_zero(uint64_t(x));
}
// One vertical dimer option, with its two horizontal continuations.
void gate(Table& v,int i,int h) {
  int a=1<<i,b=1<<((i+1)%h);
  auto step=[&](int m){
    Word x=v[m],y=v[m+a],z=v[m+b],t=v[m+a+b];
    v[m]=2*x+y+z+t;
    v[m+a]=x+z;
    v[m+b]=x+y;
    v[m+a+b]=x;
  };
  if(i+1==h) {
    for(int m=0;m<a;m+=2) step(m);
  } else {
    for(int m=0;m<int(v.size());m+=4*a)
      for(int k=m;k<m+a;++k) step(k);
  }
}
// A site in the left column of its row is processed before the right.
std::vector<int> order(int h,int k){
  std::vector<int> before(h);
  for(int y=0;y<h;++y) {
    int a=(y+h-1)%h,b=y;
    if((y+std::min(y,k))%2) std::swap(a,b);
    before[b] |= 1<<a;
  }
  int used=0;
  std::vector<int> gates;
  for(int j=0;j<h;++j) {
    int i=0;
    while(i<h && ((used>>i&1) || (before[i]&~used))) ++i;
    if(i==h) throw std::logic_error("cyclic order");
    used |= 1<<i;
    gates.push_back(i);
  }
  return gates;
}
// The last bond of a diagonal slice closes the path into a cycle.
// On its endpoints F(a,b)=(a+b,a) when absent and (a,0) when present.
void endpoint(Table& v,int stride,int selected) {
  for(int j=0;j<int(v.size());j+=2*stride)
    for(int x=j;x<j+stride;++x) {
      Word a=v[x],b=v[x+stride];
      v[x]=selected?a:a+b;
      v[x+stride]=selected?0:a;
    }
}
void diagonal(Table& v,int h) {
  Table w(v);
  for(int c=0;c<=1;++c) {
    auto& t=c?w:v;
    endpoint(t,1,c);
    for(int y=0;y<h-1;++y) gate(t,y,h);
    endpoint(t,1<<(h-1),c);
  }
  for(int i=0;i<int(v.size());++i) v[i]+=w[i];
}
void shift_to(Table& v,int keep) {
  int s=bits(*std::max_element(v.begin(),v.end()))-keep;
  if(s<0) throw std::logic_error("shift");
  for(auto& x:v) x>>=s;
}
void certify(int h,int k) {
  if(h<2 || h>22 || k<1 || k>h || (h-k)%2 || (h==k && h>16))
    throw std::invalid_argument("height or displacement");
  std::vector<int> steps;
  if(k<h) steps=order(h,k);
  int n=1<<h;
  int keep=k==h ? std::min(108,125-(7*h+2)/3) : 108;
  Table v(n,Word(1)<<(keep-1));
  for(int t=0;t<34;++t) {
    if(k==h) {
      diagonal(v,h);
      shift_to(v,keep);
    } else {
      int passed=0;
      for(int i:steps) {
        gate(v,i,h);
        ++passed;
        if(passed%8==0 || passed==h) shift_to(v,keep);
      }
    }
  }
  if(v[0]!=*std::max_element(v.begin(),v.end()) ||
     *std::min_element(v.begin(),v.end())==0) throw std::logic_error("witness");
  // Two exact unshifted transforms of 54-bit halves.
  Table a(n),b(n);
  for(int m=0;m<n;++m){a[m]=v[m]%base;b[m]=v[m]/base;}
  if(k==h){diagonal(a,h);diagonal(b,h);}
  else for(int i:steps){gate(a,i,h);gate(b,i,h);}
  // The compressed image for the component envelope fits 126 bits.
  int s=std::max(0,(7*h+2)/3-18);
  Word l=0,d=1,u=0,e=1;
  Sum den,lo,hi;
  for(int m=0;m<n;++m) {
    Word r=(b[m]<<(54-s))+(a[m]>>s);
    if(m==0 || product(r,d)<product(l,v[m])){l=r;d=v[m];}
    if(m==0 || product(r+1,e)>product(u,v[m])){u=r+1;e=v[m];}
    int p=0;
    for(int y=0;y<h;++y) p|=((m>>y)&1)<<(k==h ? h-1-y : (k+h-y)%h);
    den.add(v[p],v[m]);lo.add(v[p],a[m]);hi.add(v[p],b[m]);
  }
  std::cout << h << " " << k << " " << s << " " << dec(l) << " " << dec(d) << " " << dec(u) << " " << dec(e);
  den.print();lo.print();hi.print();
  std::cout << std::endl;

}
int main() {
  for(int h=2;h<=16;++h) certify(h,h);
  for(int h=3;h<=21;h+=2) {
    int stop=h==21 ? 11 : h==19 ? 13 : h-2;
    for(int k=1;k<=stop;k+=2) certify(h,k);
  }
  certify(16,14);
  for(int h=18;h<=22;h+=2)
    for(int k=8;k<=14;k+=2) certify(h,k);
}
