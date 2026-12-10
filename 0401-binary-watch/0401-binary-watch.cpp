class Solution {
public:
    int OnBits(int n){
        int count=0;
        while(n>0){
            if(n%2==1){
                count++;
            }
            n/=2;
        }
        return count;
    }
    vector<string> readBinaryWatch(int turnedOn) {
        vector<string>res;
        for(int h=0; h<12; h++){
            for(int m=0; m<60; m++){
                int totalOn = OnBits(h) + OnBits(m);
                if(totalOn == turnedOn){
                    string time = to_string(h) + ":";
                    if(m<10){
                        time += "0";
                    }
                    
                    time += to_string(m);
                    res.push_back(time);
                }
            }
        }
        return res;
    }
};