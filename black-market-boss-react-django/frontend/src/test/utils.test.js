import {describe,it,expect} from 'vitest';
import {negotiationOptions} from '../utils';
describe('negotiation options',()=>{
 it('discounts the first offer for a bargain hunter',()=>{const options=negotiationOptions({type:'Bargain Hunter'},{price:'100'});expect(options[0].price).toBe(82);expect(options[1].price).toBe(100);expect(options[2].price).toBeCloseTo(110)});
 it('supports premium rich-buyer offers',()=>{expect(negotiationOptions({type:'Rich Buyer'},{price:200})[0].price).toBe(210)});
});
