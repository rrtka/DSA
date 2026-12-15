/** 
 * Forward declaration of guess API.
 * @param  num   your guess
 * @return 	     -1 if num is higher than the picked number
 *			      1 if num is lower than the picked number
 *               otherwise return 0
 * int guess(int num);
 */

class Solution {
public:
    int guessNumber(int n) {
        int start=1;
        long long int stop=n;
        while(start<=stop){
            long long int mid=(start+stop)/2;
            long long int r=guess(mid);
            if (r==0){
                return mid;
            }
            else if (r==-1){
                stop=mid-1;
            }
            else{
                start=mid+1;
            }
        }
        return -1;
    }
};