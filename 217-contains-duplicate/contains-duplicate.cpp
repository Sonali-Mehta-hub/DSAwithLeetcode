class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        int n = nums.size();
        unordered_map<int,int>mp;

        for(auto x:nums){
            mp[x]++;
        }

        for(auto val:mp){
            if(val.second!=1)return true;
        }
        return false;
    }
};