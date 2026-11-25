// Recherche reproductible d'une substitution monoalphabétique par recuit simulé.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
int main(int argc,char** argv){
    if(argc!=4) return 2;
    std::vector<float> model(27*27*27*27);
    std::ifstream file(argv[1],std::ios::binary);
    if(!file.read(reinterpret_cast<char*>(model.data()),model.size()*sizeof(float))) return 1;
    std::string symbols,line,raw;
    while(std::getline(std::cin,line)) raw += line+" ";
    std::vector<int> text;
    for(char c:raw){
        if(c==' '){if(text.empty()||text.back()!=26) text.push_back(26);continue;}
        auto pos=symbols.find(c);
        if(pos==std::string::npos){pos=symbols.size();symbols+=c;}
        if(pos>=26) return 3;
        text.push_back(pos);
    }
    std::array<int,27> key;
    for(int i=0;i<27;++i) key[i]=i;
    auto score=[&](){
        float value=0;int idx=0;
        for(size_t j=0;j<text.size();++j){
            idx=(idx%19683)*27+key[text[j]];
            if(j>=3)value+=model[idx];
        }
        return value;
    };
    std::mt19937 rng(20261125);
    std::uniform_real_distribution<double> uniform(0.,1.);
    double record=-1e20;
    for(int r=0;r<std::stoi(argv[2]);++r){
        std::shuffle(key.begin(),key.begin()+26,rng);
        double current=score();
        int steps=std::stoi(argv[3]);
        for(int i=0;i<steps;++i){
            int a=rng()%symbols.size(),b=rng()%26;
            if(a==b)continue;
            std::swap(key[a],key[b]);
            double trial=score();
            double heat=std::max(0.2,12.*(1.-double(i)/steps));
            if(trial>=current||uniform(rng)<std::exp((trial-current)/heat))current=trial;
            else std::swap(key[a],key[b]);
            if(current>record){
                record=current;
                std::cout<<r<<" "<<current<<" "<<symbols<<" ";
                for(size_t j=0;j<symbols.size();++j)std::cout<<char('a'+key[j]);
                std::cout<<" ";
                for(int t:text) std::cout<<(t==26?' ':char('a'+key[t]));
                std::cout<<std::endl;
            }
        }
    }
}
