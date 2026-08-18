/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_search_item.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 13:28:52 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 14:27:18 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_btree.h"

int ft_intcmp(void *a, void *b)
{
    int x = *(int *)a;
    int y = *(int *)b;
    return x - y;
}

void *btree_search_item(t_btree *root, void *data_ref, int (*cmpf)(void *, void *))
{
    void *found;
    
    if (!root)
        return NULL;
    found = btree_search_item(root->left, data_ref, cmpf);
    if (found)
        return found;
    if (cmpf(root->item, data_ref) == 0)
        return root->item;
    return btree_search_item(root->right, data_ref, cmpf);
}

int main(void)
{
    

    btree_search_item(t_btree *root, void *data_ref, int (*cmpf)(void *, void *));
    return 0;
}