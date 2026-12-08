class Solution {
    public int trap(int[] a) {
        int lm = 0;
        int rm = 0;
        int total = 0;

        int l = 0;
        int r = a.length - 1;

        while(l < r ){
            if (a[l] < a[r]){
                if (lm > a[l]){
                    total = total + (lm - a[l]);
                }
                else{
                    lm = a[l];
                }
                l++;
            }
            else{
                if (rm > a[r]){
                    total = total + (rm - a[r]);
                }
                else{
                    rm = a[r];
                }
                r--;
            }
        }
        return total;

        
    }
}