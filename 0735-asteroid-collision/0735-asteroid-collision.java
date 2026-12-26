class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        ArrayList<Integer> a = new ArrayList<>();

        for (int ditto : asteroids) {
            boolean alive = true;
            while (alive && a.size() > 0 && ditto < 0 && a.get(a.size() - 1) > 0) {

                if (Math.abs(a.get(a.size() - 1)) < Math.abs(ditto)) {
                    a.remove(a.size() - 1);
                }
                else if (Math.abs(a.get(a.size() - 1)) == Math.abs(ditto)) {
                    a.remove(a.size() - 1);
                    alive = false;
                }
                else {
                    alive = false;
                }
            }
            if (alive) {
                a.add(ditto);
            }
        }
        int[] answer = new int[a.size()];
        for (int i = 0; i < a.size(); i++) {
            answer[i] = a.get(i);
        }
        return answer;
    }
}