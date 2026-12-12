class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        int n = nums.size();
        int count = 1;
        int numCount = 1;
        int replaceNum = 1;

        while(numCount<n){
            if(nums[numCount]!=nums[numCount-1]){
                count++;
                nums[replaceNum] = nums[numCount];
                replaceNum++;
            }
            numCount++;
        }
       

        return count;
    }
};