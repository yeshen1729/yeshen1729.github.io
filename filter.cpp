#include <bits/stdc++.h>
using namespace std;

struct AC {
    vector<unordered_map<char,int>> trie;
    vector<int> fail;
    vector<char> ed;
    AC(){
        trie.emplace_back();
        fail.emplace_back(0);
        ed.emplace_back(false);
    }
    void insert(const string &s){
        int u = 0;
        for(char c : s){
            if(!trie[u].count(c)){
                trie[u][c] = trie.size();
                trie.emplace_back();
                fail.emplace_back(0);
                ed.emplace_back(0);
            }
            u = trie[u][c];
        }
        ed[u] = true;
    }
    void build(){
        queue<int> q;
        for(auto &[c,v] : trie[0]){
            fail[v] = 0;
            q.push(v);
        }
        while(!q.empty()){
            int u = q.front(); q.pop();
            for(auto &[c,v] : trie[u]){
                int f = fail[u];
                while(f && !trie[f].count(c)) f = fail[f];
                fail[v] = trie[f].count(c) ? trie[f][c] : 0;
                ed[v] |= ed[fail[v]];
                q.push(v);
            }
        }
    }
    bool query(const string &s){
        int u = 0;
        for(char c : s){
            while(u && !trie[u].count(c)) u = fail[u];
            u = trie[u].count(c) ? trie[u][c] : 0;
            if(ed[u]) return true;
        }
        return false;
    }
} ac;

extern "C" {
    void filter_init(const char *path){
        ifstream fin(path);
        string w;
        while(fin >> w) ac.insert(w);
        ac.build();
    }
    int has_bad(const char *s){
        return ac.query(string(s)) ? 1 : 0;
    }
}

//有问题加q1475049572