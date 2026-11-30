class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap < String , Integer > hm = new HashMap<>();
        int n = arr.length ;
        for (int i = 0 ; i < n ; i++){
            if (hm.containsKey(arr[i]))
            {
                int temp = hm.get(arr[i]) ;
                temp ++ ;
                hm.put(arr[i],temp) ;
            }
            else{
                hm.put(arr[i],1) ;
            }
        }
        for (int i = 0 ; i < n ; i++){
            if (hm.get(arr[i]) == 1){
                k-- ;
            }
            if (k == 0){
                return arr[i];
            }
        }
        String a = "";
        return a;
    }

}